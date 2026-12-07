# HSK Master 5500 — Streamlit

Mini app học tiếng Trung HSK 2.0, ưu tiên HSK 4–5 và giao diện iPhone/Safari.

## Chức năng
- Tra từ bằng chữ Hán, Pinyin hoặc nghĩa tiếng Việt; nhập/xuất CSV
- Flashcard đánh dấu đã thuộc / cần ôn
- Trắc nghiệm chọn nghĩa
- Hội thoại theo tình huống, có phát âm TTS
- Luyện nghe qua TTS; ghi âm microphone để tự nghe lại
- Theo dõi điểm và backup/restore tiến độ JSON

## Số lượng từ HSK 2.0
- HSK 4: khoảng 600 từ mới; mốc tích lũy đến cấp 4 là 1.200 từ.
- HSK 5: khoảng 1.300 từ mới; mốc tích lũy đến cấp 5 là 2.500 từ.
Vì vậy danh sách từ mới riêng của HSK 4 + HSK 5 khoảng 1.900, không phải 5.500. Bản này có từ mẫu để chạy thử, chưa đóng gói toàn bộ danh sách.

## CSV
Bắt buộc: `hanzi,pinyin,meaning_vi`. Tùy chọn: `pos,level,example_zh,example_vi`.
`level` nhận 4 hoặc 5. Có thể tải CSV từ Excel dạng UTF-8.

## Chạy local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy Streamlit Community Cloud
1. Tạo repository GitHub và tải lên `app.py`, `requirements.txt`, `sample_vocab.csv`, `README.md`.
2. Vào https://share.streamlit.io/ → đăng nhập GitHub → New app.
3. Chọn repository, branch `main`, file `app.py` → Deploy.
4. Mở URL bằng Safari iPhone. Chọn Share → Add to Home Screen.

## Nguồn tham khảo danh sách tiếng Việt
Trang tài liệu HSK 2.0 tiếng Việt của Trung tâm Đào tạo Thịnh Vượng:
https://www.tiengtrungthinhvuong.com/legacy/resources
Trang này cung cấp PDF HSK 4-1, 4-2, 5-1, 5-2 có chữ Hán, Pinyin, từ loại và nghĩa tiếng Việt. Hãy kiểm tra điều khoản sử dụng/ghi nguồn trước khi phân phối lại dữ liệu.

Mốc số lượng HSK 2.0 tham khảo:
https://www.saymei.app/tools/hsk-vocabulary-list

## Giới hạn kỹ thuật
- Tiến độ dùng `st.session_state`, không phải cơ sở dữ liệu lâu dài. Streamlit Cloud có thể reset phiên; hãy tải backup JSON định kỳ. Muốn đồng bộ bền vững, tích hợp Supabase.
- Âm thanh dùng Google Translate TTS qua Internet; URL/dịch vụ có thể thay đổi.
- Microphone chỉ ghi âm để tự nghe lại, chưa chấm điểm thanh điệu tự động.
