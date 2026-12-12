import React, { useState, useEffect } from 'react';
import { UploadArea } from '../components/UploadArea';
import { ResultCard } from '../components/ResultCard';
import { HistoryList, HistoryItem } from '../components/HistoryList';
import ExplanationPanel from '../components/ExplanationPanel';
import { detectImage, detectVideo, explainImage, DetectionResult, ExplainResponse } from '../api/client';
import { Search } from 'lucide-react';

export const HomePage: React.FC = () => {
    const [fileType, setFileType] = useState<'image' | 'video'>('image');
    const [isLoading, setIsLoading] = useState(false);
    const [result, setResult] = useState<DetectionResult | null>(null);
    const [error, setError] = useState<string | null>(null);
    const [filePreview, setFilePreview] = useState<string | null>(null);
    const [selectedFile, setSelectedFile] = useState<File | null>(null);
    const [history, setHistory] = useState<HistoryItem[]>([]);

    // Explanation state
    const [isExplaining, setIsExplaining] = useState(false);
    const [explainResult, setExplainResult] = useState<ExplainResponse | null>(null);

    useEffect(() => {
        const saved = localStorage.getItem('detectionHistory');
        if (saved) {
            try {
                setHistory(JSON.parse(saved));
            } catch (e) {
                console.error("Failed to parse history", e);
            }
        }
    }, []);

    const saveToHistory = (res: DetectionResult, fileName: string) => {
        const newItem: HistoryItem = {
            ...res,
            fileName,
            timestamp: new Date().toLocaleString()
        };
        const newHistory = [newItem, ...history].slice(0, 5);
        setHistory(newHistory);
        localStorage.setItem('detectionHistory', JSON.stringify(newHistory));
    };

    const handleFileSelect = async (file: File) => {
        setIsLoading(true);
        setError(null);
        setResult(null);
        setExplainResult(null);
        setSelectedFile(file);

        // Create preview
        const objectUrl = URL.createObjectURL(file);
        setFilePreview(objectUrl);

        try {
            let res;
            if (fileType === 'image') {
                res = await detectImage(file);
            } else {
                res = await detectVideo(file);
            }
            setResult(res);
            saveToHistory(res, file.name);
        } catch (err: any) {
            console.error(err);
            setError(err.response?.data?.detail || "An unexpected error occurred. Please ensure the backend is running.");
        } finally {
            setIsLoading(false);
        }
    };

    const handleExplain = async () => {
        if (!selectedFile || fileType !== 'image') return;

        setIsExplaining(true);
        try {
            const res = await explainImage(selectedFile);
            setExplainResult(res);
        } catch (err: any) {
            console.error(err);
            // Optionally set an error state specific to explanation
            alert("Could not generate explanation. Please try again.");
        } finally {
            setIsExplaining(false);
        }
    };

    const handleReset = () => {
        setResult(null);
        setError(null);
        setFilePreview(null);
        setExplainResult(null);
        setSelectedFile(null);
        if (filePreview) {
            URL.revokeObjectURL(filePreview);
        }
    };

    return (
        <div className="container mx-auto px-4 py-8">
            <div className="text-center mb-12">
                <h1 className="text-4xl md:text-5xl font-extrabold text-blue-900 mb-4 tracking-tight">
                    Deepfake Detection
                </h1>
                <p className="text-xl text-gray-600 max-w-2xl mx-auto">
                    Upload an image or video to analyze it using our advanced AI algorithm for potential manipulation.
                </p>
            </div>

            {!result && !error && (
                <UploadArea
                    onFileSelect={handleFileSelect}
                    isLoading={isLoading}
                    type={fileType}
                    setType={setFileType}
                />
            )}

            {(result || error) && (
                <div className="max-w-2xl mx-auto">
                    <ResultCard
                        result={result}
                        error={error}
                        filePreview={filePreview}
                        fileType={fileType}
                        onReset={handleReset}
                    />

                    {/* Explain Button */}
                    {result && fileType === 'image' && !explainResult && !error && (
                        <div className="mt-6 flex justify-center">
                            <button
                                onClick={handleExplain}
                                disabled={isExplaining}
                                className="group relative inline-flex items-center justify-center gap-2 px-8 py-3 font-semibold text-white transition-all duration-200 bg-gradient-to-r from-blue-600 to-indigo-600 rounded-full hover:from-blue-700 hover:to-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-600 shadow-lg hover:shadow-xl disabled:opacity-70 disabled:cursor-not-allowed"
                            >
                                {isExplaining ? (
                                    <>
                                        <svg className="w-5 h-5 animate-spin -ml-1" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                                            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                                            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                                        </svg>
                                        Đang Phân Tích Chi Tiết...
                                    </>
                                ) : (
                                    <>
                                        <Search className="w-5 h-5" />
                                        Phân Tích Chi Tiết AI
                                    </>
                                )}
                            </button>
                        </div>
                    )}

                    {/* Explanation Result */}
                    {explainResult && filePreview && (
                        <div className="animate-in fade-in slide-in-from-bottom-5 duration-500">
                            <ExplanationPanel
                                data={explainResult}
                                originalImageUrl={filePreview}
                            />
                        </div>
                    )}
                </div>
            )}

            <HistoryList history={history} />
        </div>
    );
};
