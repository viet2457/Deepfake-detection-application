# 🕵️‍♂️ Robust GAN-Based CNN Deepfake Detection Pipeline

Dự án này là một hệ thống toàn diện để phát hiện **Deepfake**, kết hợp sức mạnh của **Generative Adversarial Networks (GAN)** để tăng cường dữ liệu và **Convolutional Neural Networks (CNN)** để phân loại chính xác. Hệ thống đi kèm với một ứng dụng web hiện đại (Full-stack) cho phép người dùng cuối dễ dàng kiểm tra tính xác thực của hình ảnh và video.

![Project Status](https://img.shields.io/badge/Status-Active-success)
![Python](https://img.shields.io/badge/Backend-FastAPI-blue)
![React](https://img.shields.io/badge/Frontend-React_TypeScript-blue)
![Docker](https://img.shields.io/badge/Deployment-Docker-orange)

## 🌟 Tính Năng Nổi Bật

### 🧠 Core AI/ML
*   **Data Augmentation với GAN**: Sử dụng DCGAN (Deep Convolutional GAN) để sinh ra các mẫu dữ liệu giả (fake), giúp cân bằng tập dữ liệu và làm cho mô hình CNN phân loại bền vững hơn (robust).
*   **CNN Classifier**: Mô hình mạng nơ-ron tích chập được tối ưu hóa để nhận diện các dấu hiệu giả mạo tinh vi trong ảnh.
*   **Hỗ Trợ Video**: Khả năng phân tích video bằng cách trích xuất frame và tổng hợp kết quả dự đoán.
*   **Explainable AI (XAI)**:
    *   Sử dụng kỹ thuật **Grad-CAM** để tạo bản đồ nhiệt (heatmap), hiển thị các vùng mô hình tập trung chú ý.
    *   Cung cấp giải thích bằng ngôn ngữ tự nhiên dựa trên kết quả phân tích.
    *   Giúp người dùng hiểu *tại sao* mô hình lại đưa ra dự đoán đó.

### 💻 Ứng Dụng Web (Web App)
*   **Giao Diện Hiện Đại**: Frontend được xây dựng bằng **React** và **TypeScript** với phong cách thiết kế Glassmorphism đẹp mắt.
*   **Kéo & Thả (Drag & Drop)**: Hỗ trợ upload ảnh và video dễ dàng.
*   **Lịch Sử Kiểm Tra**: Tự động lưu và hiển thị lại lịch sử các lần kiểm tra trước đó (sử dụng LocalStorage).
*   **Kết Quả Chi Tiết**: Hiển thị xác suất Thật/Giả (Real/Fake) và độ tin cậy của mô hình.

---

## 📂 Cấu Trúc Dự Án

```
Deepfake detection - Application/
├── backend/               # Backend Service (FastAPI)
│   ├── app/               # Source code chính
│   │   ├── main.py        # Entry point & Config
│   │   ├── routes/        # API Endpoints
│   │   └── services/      # AI Model Inference Logic
│   ├── best_deepfake_model_fixed.keras  # File Model đã huấn luyện
│   ├── Dockerfile         # Cấu hình Docker cho Backend
│   └── requirements.txt   # Các thư viện Python cần thiết
├── frontend/              # Frontend Web App (React + Vite)
│   ├── src/               # Source code React
│   ├── Dockerfile         # Cấu hình Docker cho Frontend
│   └── package.json       # Dependencies
├── data/                  # (Optional) Thư mục dữ liệu training
├── Deepfake.ipynb         # Notebook nghiên cứu & huấn luyện gốc
├── docker-compose.yml     # Orchestration cho toàn bộ hệ thống
└── README.md              # Tài liệu này
```

---

## 🚀 Hướng Dẫn Cài Đặt & Chạy Ứng Dụng

Cách đơn giản và khuyến nghị nhất để chạy dự án là sử dụng **Docker Compose**.

### Cách 1: Chạy bằng Docker (Khuyên Dùng)

**Yêu cầu**: Cài đặt [Docker Desktop](https://www.docker.com/products/docker-desktop).

1.  **Clone dự án** (hoặc tải source code về máy).
2.  **Kiểm tra file model**: Đảm bảo file `best_deepfake_model_fixed.keras` nằm trong thư mục `backend/`.
3.  **Khởi chạy**:
    Mở terminal tại thư mục gốc của dự án và chạy:

    ```bash
    docker-compose up --build
    ```

4.  **Truy cập ứng dụng**:
    *   **Web App**: [http://localhost:3000](http://localhost:3000)
    *   **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)

### Cách 2: Chạy Thủ Công (Local Development)

Nếu bạn muốn chạy trực tiếp không qua Docker (ví dụ để debug sâu):

#### 1. Backend (Python/FastAPI)
```bash
cd backend
# Tạo môi trường ảo (khuyên dùng)
python -m venv venv
# Windows:
.\venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Cài đặt thư viện
pip install -r requirements.txt

# Chạy server
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
*Backend sẽ chạy tại `http://localhost:8000`*

#### 2. Frontend (Node.js/React)
```bash
cd frontend
# Cài đặt dependencies
npm install

# Chạy dev server
npm run dev
```
*Frontend sẽ chạy tại `http://localhost:5173` (hoặc port khác tùy Vite cấu hình)*

> **Lưu ý**: Nếu chạy thủ công, bạn cần đảm bảo Frontend gọi đúng địa chỉ API của Backend (mặc định là `localhost:8000`).

---

## 🧪 Pipeline Huấn Luyện (Training)

Nếu bạn muốn tự huấn luyện lại mô hình từ đầu, vui lòng tham khảo file `Deepfake.ipynb` hoặc các script training trong thư mục gốc.

1.  **Chuẩn bị dữ liệu**: Đặt ảnh vào `dataset/real_images/` và `dataset/fake_images/`.
2.  **Training**: Chạy các cells trong Jupyter Notebook hoặc script `main.py` (nếu có).
3.  **Xuất Model**: Sau khi train xong, file model `.keras` hoặc `.h5` sẽ được tạo ra. Hãy chép nó vào thư mục `backend/` để ứng dụng web sử dụng.

## 🛠️ Công Nghệ Sử Dụng

*   **Core**: Python 3.11, TensorFlow 2.x / Keras
*   **Backend**: FastAPI, Uvicorn, Python-Multipart
*   **Frontend**: React 18, TypeScript, TailwindCSS, Vite
*   **DevOps**: Docker, Docker Compose

## 🤝 Đóng Góp

Mọi đóng góp đều được hoan nghênh! Hãy tạo Pull Request hoặc mở Issue nếu bạn tìm thấy lỗi.
