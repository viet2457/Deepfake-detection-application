import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api';

const client = axios.create({
    baseURL: API_BASE_URL,
});

export interface DetectionResult {
    label: 'real' | 'deepfake';
    confidence: number;
    runtime_ms: number;
    processed_frames?: number;
}

export const checkHealth = async () => {
    const response = await client.get('/health');
    return response.data;
};

export const detectImage = async (file: File): Promise<DetectionResult> => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await client.post('/detect/image', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
    return response.data;
};

export const detectVideo = async (file: File): Promise<DetectionResult> => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await client.post('/detect/video', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
    return response.data;
};

export interface ExplainResponse {
    label: 'real' | 'deepfake';
    confidence: number;
    explanation_text: string;
    heatmap_base64: string;
    metadata: {
        top_region: string;
        focus_area: string;
    };
}

export const explainImage = async (file: File): Promise<ExplainResponse> => {
    const formData = new FormData();
    formData.append('file', file);

    const response = await client.post('/detect/image/explain', formData, {
        headers: {
            'Content-Type': 'multipart/form-data',
        },
    });
    return response.data;
};
