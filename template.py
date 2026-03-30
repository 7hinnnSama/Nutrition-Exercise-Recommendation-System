import os
from pathlib import Path

# Khai báo các thư mục và file cần thiết theo chuẩn ML Project
list_of_files = [
    "data/raw/.gitkeep",
    "data/interim/.gitkeep",
    "data/processed/.gitkeep",
    "models/.gitkeep",
    "notebooks/.gitkeep",
    "reports/figures/.gitkeep",
    "src/__init__.py",
    "src/data/make_dataset.py",
    "src/features/build_features.py",
    "src/models/train_model.py",
    "src/models/predict_model.py",
    "requirements.txt",
    "README.md",
    ".gitignore"
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)
    
    # Tạo thư mục nếu chưa có
    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        
    # Tạo file trống
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass

print("Đã tạo xong cấu trúc thư mục dự án chuẩn!")