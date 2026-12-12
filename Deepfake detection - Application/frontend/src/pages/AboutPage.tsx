import React from 'react';
import { ShieldAlert, Info } from 'lucide-react';

export const AboutPage: React.FC = () => {
    return (
        <div className="container mx-auto px-4 py-12 max-w-3xl">
            <h1 className="text-3xl font-bold text-gray-800 mb-8">About This Tool</h1>

            <div className="prose prose-lg text-gray-600">
                <p className="mb-6">
                    This application utilizes a Deep Learning model trained to distinguish between authentic face images/videos and deepfakes.
                    It processes media through a Convolutional Neural Network (CNN) pipeline to identify artifacts common in generated content.
                </p>

                <h2 className="text-2xl font-semibold text-gray-800 mt-8 mb-4">How it works</h2>
                <ul className="list-disc pl-5 space-y-2 mb-6">
                    <li><strong>Preprocessing:</strong> Images are resized to 64x64 and normalized. Videos are sampled frame-by-frame.</li>
                    <li><strong>Inference:</strong> A pre-trained Keras model predicts the probability of the content being "Fake" or "Real".</li>
                    <li><strong>Analysis:</strong> For videos, results from multiple frames are aggregated to form a final verdict.</li>
                </ul>

                <h2 className="text-2xl font-semibold text-gray-800 mt-8 mb-4">Limitations</h2>
                <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4 mb-8">
                    <div className="flex items-start">
                        <ShieldAlert className="text-yellow-600 mt-1 mr-4 flex-shrink-0" />
                        <div>
                            <p className="font-bold text-yellow-800">Important notice </p>
                            <p className="text-sm mt-1 text-yellow-700">
                                <strong> False positives (labeling real media as fake) and false negatives (missing deepfakes) can occur.</strong>
                            </p>
                        </div>
                    </div>
                </div>

                <div className="flex items-start bg-blue-50 border-l-4 border-blue-400 p-4">
                    <Info className="text-blue-600 mt-1 mr-4 flex-shrink-0" />
                    <p className="text-sm text-blue-700">
                        Nguyễn Hoàng Việt
                    </p>
                </div>
            </div>
        </div>
    );
};
