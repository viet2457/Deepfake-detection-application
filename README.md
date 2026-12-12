# Deepfake Detection Collection

Kho lưu trữ tổng hợp **4 thư mục dự án, nghiên cứu và ứng dụng web phát hiện Deepfake** (`Deepfake detection`):

## Cấu trúc thư mục

1. **`Deepfake detection/`** — Notebook huấn luyện/lý thuyết (`Deepfake.ipynb`, `theoretical-base.ipynb`), script nạp/sinh dữ liệu (`data_loader.py`, `dummy_data_gen.py`), biểu đồ thống kê, tài liệu (`README.md`, `EXPLANATION.md`, `Note.md`), model `best_deepfake_model_fixed.keras` và bộ bài báo tham khảo `Paper về deepfake/`.
2. **`Deepfake detection - Application/`** — Ứng dụng Web Full-stack (`docker-compose.yml`), **Backend FastAPI** (`backend/` kèm Grad-CAM explainability, inference API và model `best_deepfake_model_fixed.keras`), **Frontend React + TypeScript + Vite** (`frontend/`), các script kiểm tra/nhật ký phân tích và bộ bài báo tham khảo.
3. **`Deepfake detection - Backup/`** — Bản sao lưu mã nguồn huấn luyện CNN/GAN (`main.py`, `models.py`, `train_cnn.py`, `train_gan.py`), notebook, tài liệu và model `best_deepfake_model_fixed.keras`.
4. **`Deepfake detection GAN/`** — Các biến thể notebook thử nghiệm MTCNN & Data Augmentation (`Deepfake_MTCNN,_Traditional_data_augmentation.ipynb`, `Deepfake_MTCNN,_no_Data_augmentation.ipynb`, `Deepfake_no_MTCNN,_no_Data_augement.ipynb`), `EDSR_x4.pb`, model `best_deepfake_model_fixed.keras`, `requirements.txt` và biểu đồ kết quả.

## Lưu ý về dữ liệu (Datasets) & Cài đặt

- Để phù hợp giới hạn dung lượng của GitHub, các thư mục dữ liệu gốc/tiền xử lý dung lượng lớn (~58.3 GB) gồm `FF++/`, `dataset/`, `dataset_*/`, `processed_dataset_mtcnn/`, `preprocessed_output/`, `archive/`, `output/` cùng `node_modules/` và `__pycache__/` đã được loại trừ qua `.gitignore`.
- Khi chạy lại ứng dụng Web trong `Deepfake detection - Application/`:
  ```bash
  cd "Deepfake detection - Application"
  docker compose up --build
  ```
  Hoặc cài đặt thủ công `backend/requirements.txt` (Python) và `npm install` trong `frontend/`.
