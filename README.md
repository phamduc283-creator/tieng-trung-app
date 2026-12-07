# HSK Master 5500 — HSK 3.0 (PDF-integrated build)

Ứng dụng Streamlit tối ưu giao diện di động, tích hợp dữ liệu trực tiếp từ hai PDF người dùng cung cấp.

## Dữ liệu đã trích xuất
- HSK 4: 1.000 mục, số thứ tự 1001–2000.
- HSK 5: 1.600 mục, số thứ tự 2001–3600.
- Tổng cộng: 2.600 mục từ vựng, giữ các trường chữ Hán, Pinyin, từ loại và nghĩa tiếng Việt theo PDF.
- Hai cột ví dụ để trống vì PDF nguồn không cung cấp câu ví dụ cho từng mục; không tự tạo nội dung giả định.

## Tệp
- `app.py`: ứng dụng Streamlit.
- `vocabulary.csv`: dữ liệu 2.600 từ trích xuất từ hai PDF.
- `requirements.txt`: thư viện cần cài.
- `sample_vocab.csv`: dữ liệu mẫu ban đầu, không dùng làm dữ liệu mặc định.

## Chạy local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, `vocabulary.csv`, `README.md` lên cùng một GitHub repository.
2. Vào https://share.streamlit.io/ → New app.
3. Chọn repository, branch `main`, main file `app.py` → Deploy.
4. Mở link bằng Safari iPhone; có thể chọn Share → Add to Home Screen.

## Chức năng
Tra cứu và lọc HSK 4/5, Flashcard, trắc nghiệm, hội thoại, TTS, ghi âm tự nghe lại, backup/restore tiến độ. Microphone chưa tự động chấm điểm thanh điệu. Tiến độ session nên backup JSON định kỳ.
