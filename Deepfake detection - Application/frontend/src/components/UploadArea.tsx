import React, { useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, Video, Image as ImageIcon } from 'lucide-react';
import { clsx } from 'clsx';

interface UploadAreaProps {
    onFileSelect: (file: File) => void;
    isLoading: boolean;
    type: 'image' | 'video';
    setType: (type: 'image' | 'video') => void;
}

export const UploadArea: React.FC<UploadAreaProps> = ({ onFileSelect, isLoading, type, setType }) => {
    const onDrop = useCallback((acceptedFiles: File[]) => {
        if (acceptedFiles.length > 0) {
            onFileSelect(acceptedFiles[0]);
        }
    }, [onFileSelect]);

    const { getRootProps, getInputProps, isDragActive } = useDropzone({
        onDrop,
        disabled: isLoading,
        accept: type === 'image'
            ? { 'image/*': [] }
            : { 'video/*': [] },
        multiple: false
    });

    return (
        <div className="w-full max-w-2xl mx-auto">
            <div className="mb-4 flex gap-4 justify-center">
                <button
                    onClick={() => setType('image')}
                    className={clsx(
                        "flex items-center gap-2 px-4 py-2 rounded-lg transition-colors border-2",
                        type === 'image'
                            ? "border-blue-500 bg-blue-50 text-blue-700 font-bold"
                            : "border-transparent bg-gray-100 hover:bg-gray-200"
                    )}
                    disabled={isLoading}
                >
                    <ImageIcon size={20} />
                    Image
                </button>
                <button
                    onClick={() => setType('video')}
                    className={clsx(
                        "flex items-center gap-2 px-4 py-2 rounded-lg transition-colors border-2",
                        type === 'video'
                            ? "border-blue-500 bg-blue-50 text-blue-700 font-bold"
                            : "border-transparent bg-gray-100 hover:bg-gray-200"
                    )}
                    disabled={isLoading}
                >
                    <Video size={20} />
                    Video
                </button>
            </div>

            <div
                {...getRootProps()}
                className={clsx(
                    "border-4 border-dashed rounded-3xl p-12 text-center cursor-pointer transition-colors min-h-[300px] flex flex-col items-center justify-center",
                    isDragActive ? "border-blue-500 bg-blue-50" : "border-gray-200 hover:border-gray-300 hover:bg-gray-50",
                    isLoading && "opacity-50 cursor-not-allowed"
                )}
            >
                <input {...getInputProps()} />
                {isLoading ? (
                    <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-500 mb-4" />
                ) : (
                    <Upload size={48} className="text-gray-400 mb-4" />
                )}
                <p className="text-xl font-medium text-gray-700">
                    {isDragActive
                        ? "Drop the file here..."
                        : `Drag & drop ${type} here, or click to select`}
                </p>
                <p className="text-gray-500 mt-2">
                    Supports {type === 'image' ? "JPG, PNG, JPEG" : "MP4, AVI, MOV"}
                </p>
            </div>
        </div>
    );
};
