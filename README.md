# 中文会话 HSK4–5 — bản mở rộng

## Tính năng
- Từ vựng: tìm kiếm, lọc, phân trang, đánh dấu đã học.
- TTS: giọng nữ `zh-CN-XiaoxiaoNeural` và nam `zh-CN-YunxiNeural` qua `edge-tts`.
- Luyện nói: ghi âm bằng `st.audio_input`, nhận diện tiếng Trung bằng OpenAI `gpt-4o-mini-transcribe`.
- AI roleplay: đồng nghiệp, quản lý, R&D, QE/QC, đối tác dự án bằng `gpt-4o-mini`.
- Tiến độ: SQLite lưu từ đã học, hoạt động, lịch sử AI/speech; tải CSV.

## Deploy trên Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, `vocab.csv` lên thư mục gốc repository.
2. Main file path: `app.py`.
3. Trong Streamlit Cloud → App → Settings → Secrets, thêm:

```toml
OPENAI_API_KEY = "sk-..."
```

4. Redeploy ứng dụng.

Không commit API key vào GitHub. OpenAI API có thể tính phí riêng theo mức sử dụng. Không cần API key cho phần từ vựng và TTS; TTS cần Internet từ máy chủ.

## Ghi chú iPhone
- Mở app bằng Safari; cấp quyền Microphone khi được hỏi.
- `st.audio_input` cần phiên bản Streamlit tương thích và trình duyệt cho phép micro.
- Nhận diện giọng nói cần kết nối Internet và API key. Kết quả là văn bản nhận diện, chưa phải đánh giá chuẩn xác thanh điệu/phát âm.

## Lưu dữ liệu dài hạn
Bản này dùng SQLite để ghi tiến độ trên máy chủ. Ổ đĩa của Streamlit Community Cloud không đảm bảo lưu bền qua mọi lần khởi động/redeploy. Để đồng bộ nhiều thiết bị và lưu lâu dài, cần chuyển bảng `learned`/`events` sang Supabase hoặc PostgreSQL.

## Dữ liệu từ vựng
`vocab.csv` giữ nguyên từ gói trước. Gói hiện tại không tự tạo thêm từ giả để đạt 10.000 mục; cần bổ sung và kiểm duyệt dữ liệu thực tế.
