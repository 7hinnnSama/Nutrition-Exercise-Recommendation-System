## 1. Mục tiêu dự án
Xây dựng hệ thống cá nhân hóa sức khỏe tự động:
1. **Dự đoán thể trạng:** Dùng thuật toán **Random Forest** phân loại người dùng (Thiếu cân, Bình thường, Béo phì...) dựa trên chỉ số BMI và thói quen sinh hoạt.
2. **Gợi ý cá nhân hóa:** Dùng thuật toán **KNN** để gợi ý thực đơn và bài tập phù hợp với thể trạng vừa dự đoán.

---

## 2. Phân công nhiệm vụ cụ thể

### Đỗ Nhi
- Cấu hình kiến trúc dự án, Git, môi trường ảo.
- Viết Data Pipeline: Xử lý dữ liệu thô thành sạch (`src/data/make_dataset.py`).
- Viết API/Giao diện: Tích hợp mô hình đã train vào hệ thống để dự đoán người dùng mới (`src/models/predict_model.py` và `app.py`).

### Mai Trâm
**Nhiệm vụ**
1. Phân tích khám phá dữ liệu (EDA) vẽ biểu đồ tìm hiểu các biến.
2. Huấn luyện (Train) mô hình Random Forest và KNN. Tìm ra tham số tốt nhất.
**Cách làm:**
- **NƠI LÀM VIỆC:** Chỉ tạo file và làm việc trong thư mục `notebooks/` (dùng file đuôi `.ipynb` cho dễ vẽ biểu đồ).
- **DỮ LIỆU:** Lấy 2 file data từ thư mục `data/processed/` (KHÔNG lấy từ `data/raw`).
- **BÀN GIAO:** Khi train xong model, dùng thư viện `joblib` hoặc `pickle` lưu mô hình lại thành file đuôi `.pkl` và BỎ VÀO THƯ MỤC `models/` để t ráp vào app.

### 📝 Hạnh Quyên
**Nhiệm vụ:**
1. Tạo từ điển dữ liệu (Giải thích các cột trong file CSV nghĩa là gì).
2. Viết báo cáo Word, PDF tổng kết toàn bộ dự án để nộp thầy.
**Cách làm:**
- **NƠI LÀM VIỆC:** Thư mục `docs/` (chứa file Word báo cáo) và `references/` (chứa từ điển dữ liệu, tài liệu tham khảo).
- Bám sát tiến độ của Mai Trâm để chụp ảnh biểu đồ nhét vào báo cáo.

---

## 3. Hướng dẫn cài đặt code chạy trên máy cá nhân (Đọc kỹ!)

Làm ĐÚNG THỨ TỰ từng bước sau để không bị lỗi:

**Bước 1: Tải code về máy**
Mở Terminal / Git Bash gõ:
`git clone https://github.com/7hinnnSama/Nutrition-Exercise-Recommendation-System.git`

**Bước 2: Mở dự án trong VS Code**
Mở folder vừa tải về bằng VS Code. Mở Terminal của VS Code (Ctrl + ~).

**Bước 3: Tạo và kích hoạt môi trường ảo (Bắt buộc)**
- Gõ lệnh tạo: `python -m venv venv`
- Gõ lệnh kích hoạt (Windows): `.\venv\Scripts\activate`
*(Nếu thấy chữ `(venv)` hiện ở đầu dòng Terminal là thành công).*

**Bước 4: Cài đặt thư viện**
- Gõ lệnh: `pip install -r requirements.txt`

**Bước 5: Lấy Dữ liệu (Quan trọng)**
Vì file data quá nặng nên đã bị chặn không đưa lên Git.
- Tao sẽ gửi 2 file data gốc (`nutrition.csv` và `ObesityDataSet_raw_and_data_sinthetic.csv`).
- Bỏ 2 file đó vào thư mục `data/raw/`.
- Chạy lệnh này để máy tự động làm sạch data: `python src/data/make_dataset.py`
*(Chạy xong sẽ thấy data sạch xuất hiện trong thư mục `data/processed/`).*

---

## 4. Quy tắc đẩy code lên nhóm
Mỗi khi làm xong việc của mình (ví dụ MT train xong model, HQ viết xong 1 đoạn báo cáo), làm đúng 4 lệnh sau để nộp bài lên GitHub:

1. `git pull` *(luôn lấy code mới nhất về trước để không đè code của nhau)*
2. `git add .`
3. `git commit -m "Ghi chú ngắn gọn việc vừa làm. VD: EDA xong file béo phì"` -> vd: git commit -m "xong bla bla"
4. `git push`

**Tuyệt đối không xóa hay sửa code trong thư mục `src/`**