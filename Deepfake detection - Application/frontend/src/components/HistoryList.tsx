import React from 'react';
import { DetectionResult } from '../api/client';
import { Clock } from 'lucide-react';
import { clsx } from 'clsx';

export interface HistoryItem extends DetectionResult {
    fileName: string;
    timestamp: string;
}

interface HistoryListProps {
    history: HistoryItem[];
}

export const HistoryList: React.FC<HistoryListProps> = ({ history }) => {
    if (history.length === 0) return null;

    return (
        <div className="w-full max-w-2xl mx-auto mt-12 mb-12">
            <h3 className="text-xl font-bold text-gray-800 mb-4 flex items-center gap-2">
                <Clock size={20} /> Recent Analysis
            </h3>
            <div className="bg-white rounded-2xl shadow overflow-hidden">
                {history.map((item, index) => (
                    <div key={index} className="border-b border-gray-100 last:border-0 p-4 flex items-center justify-between hover:bg-gray-50 transition-colors">
                        <div>
                            <p className="font-medium text-gray-800 truncate max-w-[200px] md:max-w-xs">{item.fileName}</p>
                            <p className="text-xs text-gray-400">{item.timestamp}</p>
                        </div>
                        <div className="flex items-center gap-4">
                            <span className="text-sm text-gray-500 hidden md:block">{(item.confidence * 100).toFixed(1)}%</span>
                            <span className={clsx(
                                "px-3 py-1 rounded-full text-xs font-bold uppercase w-24 text-center",
                                item.label === 'deepfake' ? "bg-red-100 text-red-700" : "bg-green-100 text-green-700"
                            )}>
                                {item.label}
                            </span>
                        </div>
                    </div>
                ))}
            </div>
        </div>
    );
};
