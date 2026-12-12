import React, { useState } from 'react';
import { ExplainResponse } from '../api/client';
import { AlertTriangle, CheckCircle, Info } from 'lucide-react';

interface ExplanationPanelProps {
    data: ExplainResponse;
    originalImageUrl: string;
}

const ExplanationPanel: React.FC<ExplanationPanelProps> = ({ data, originalImageUrl }) => {
    const [viewMode, setViewMode] = useState<'side-by-side' | 'slider'>('side-by-side');

    const isDeepfake = data.label === 'deepfake';
    const confidencePercent = (data.confidence * 100).toFixed(1);

    return (
        <div className="bg-white rounded-xl shadow-lg overflow-hidden border border-gray-100 mt-8">
            <div className={`p-6 ${isDeepfake ? 'bg-red-50' : 'bg-green-50'} border-b border-gray-200`}>
                <div className="flex items-center gap-3 mb-2">
                    {isDeepfake ? (
                        <AlertTriangle className="text-red-600 w-8 h-8" />
                    ) : (
                        <CheckCircle className="text-green-600 w-8 h-8" />
                    )}
                    <h2 className={`text-2xl font-bold ${isDeepfake ? 'text-red-800' : 'text-green-800'}`}>
                        {isDeepfake ? 'PHÁT HIỆN DẤU HIỆU DEEPFAKE' : 'CÓ VẺ LÀ ẢNH THẬT'}
                    </h2>
                </div>
                <p className="text-gray-700 ml-11">
                    Độ tin cậy của mô hình: <span className="font-bold">{confidencePercent}%</span>
                </p>
            </div>

            <div className="p-6">
                <div className="flex flex-col lg:flex-row gap-8">
                    {/* Visual Analysis Section */}
                    <div className="flex-1 space-y-4">
                        <div className="flex justify-between items-center mb-2">
                            <h3 className="font-bold text-lg text-gray-800 flex items-center gap-2">
                                <Info size={18} /> Phân Tích Trực Quan (Heatmap)
                            </h3>
                            <div className="flex bg-gray-100 rounded-lg p-1 text-sm">
                                <button
                                    className={`px-3 py-1 rounded-md transition-colors ${viewMode === 'side-by-side' ? 'bg-white shadow text-blue-600' : 'text-gray-500'}`}
                                    onClick={() => setViewMode('side-by-side')}
                                >
                                    So Sánh
                                </button>
                                {/* Slider mode could be implemented for advanced UI */}
                            </div>
                        </div>

                        <div className="grid grid-cols-2 gap-4">
                            <div className="space-y-2">
                                <p className="text-sm font-medium text-center text-gray-500">Ảnh Gốc</p>
                                <div className="aspect-square bg-gray-100 rounded-lg overflow-hidden relative border border-gray-200">
                                    <img
                                        src={originalImageUrl}
                                        alt="Original"
                                        className="w-full h-full object-contain"
                                    />
                                </div>
                            </div>
                            <div className="space-y-2">
                                <p className="text-sm font-medium text-center text-gray-500">Vùng Quan Tâm (Heatmap)</p>
                                <div className="aspect-square bg-gray-100 rounded-lg overflow-hidden relative border border-gray-200">
                                    <img
                                        src={data.heatmap_base64}
                                        alt="Heatmap"
                                        className="w-full h-full object-contain"
                                    />
                                    {/* Overlay legend if needed */}
                                </div>
                            </div>
                        </div>

                        <div className="bg-blue-50 p-3 rounded-md text-xs text-blue-800 flex gap-2">
                            <Info size={16} className="shrink-0 mt-0.5" />
                            <span>
                                <strong>Biểu đồ nhiệt (Heatmap):</strong> Các vùng màu đỏ/vàng là nơi mô hình AI tập trung phân tích để đưa ra quyết định. Đối với Deepfake, đây thường là các vùng có lỗi ghép nối.
                            </span>
                        </div>
                    </div>

                    {/* Textual Analysis Section */}
                    <div className="flex-1 space-y-6">
                        <div>
                            <h3 className="font-bold text-lg text-gray-800 mb-3">Giải Thích Chi Tiết</h3>
                            <div className="bg-gray-50 p-4 rounded-xl border border-gray-200 leading-relaxed text-gray-700">
                                {data.explanation_text}
                            </div>
                        </div>

                        <div>
                            <h3 className="font-bold text-sm text-gray-500 uppercase tracking-wider mb-3">Dữ Liệu Kỹ Thuật</h3>
                            <div className="grid grid-cols-2 gap-4">
                                <div className="bg-white p-3 rounded-lg border border-gray-200 shadow-sm">
                                    <p className="text-xs text-gray-400 mb-1">Khu vực tập trung nhất</p>
                                    <p className="font-semibold text-gray-800">{data.metadata.top_region}</p>
                                </div>
                                <div className="bg-white p-3 rounded-lg border border-gray-200 shadow-sm">
                                    <p className="text-xs text-gray-400 mb-1">Vùng phân tích</p>
                                    <p className="font-semibold text-gray-800">{data.metadata.focus_area}</p>
                                </div>
                            </div>
                        </div>


                    </div>
                </div>
            </div>
        </div>
    );
};

export default ExplanationPanel;
