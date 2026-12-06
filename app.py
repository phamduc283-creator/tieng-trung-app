import streamlit as st
import pandas as pd
from pathlib import Path
import sqlite3, hashlib, asyncio, os, tempfile, json
from datetime import datetime, date

st.set_page_config(page_title="中文会话 HSK4–5", page_icon="🇨🇳", layout="centered")
BASE = Path(__file__).parent
DB = BASE / "learning_history.db"
AUDIO_DIR = BASE / ".audio_cache"
AUDIO_DIR.mkdir(exist_ok=True)
REQUIRED = ["hanzi","pinyin","meaning_vi","level","topic","example_zh","example_pinyin","example_vi"]

st.markdown("""<style>
.block-container{max-width:850px;padding:1rem .8rem 3rem}
.hero{background:linear-gradient(135deg,#173f37,#28745e);padding:1.2rem;border-radius:18px;color:white}
.hero h1{color:white;margin:0;font-size:1.8rem}.hero p{color:#d8eee5;margin:.35rem 0 0}
.hanzi{font-size:2rem;font-weight:750;line-height:1.35}.py{color:#138566;font-weight:650}
.stButton>button{min-height:2.7rem;border-radius:12px}
</style>""", unsafe_allow_html=True)

@st.cache_data
def load_vocab():
    df = pd.read_csv(BASE / "vocab.csv", dtype=str).fillna("")
    for c in REQUIRED:
        if c not in df: df[c] = ""
    return df.drop_duplicates(subset=["hanzi"], keep="first")

def db_conn():
    con=sqlite3.connect(DB, check_same_thread=False)
    con.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY, learner TEXT, event TEXT, item TEXT, detail TEXT, created_at TEXT)")
    con.execute("CREATE TABLE IF NOT EXISTS learned (learner TEXT, hanzi TEXT, learned_at TEXT, PRIMARY KEY(learner,hanzi))")
    con.commit(); return con

def log_event(learner,event,item="",detail=""):
    with db_conn() as con:
        con.execute("INSERT INTO events(learner,event,item,detail,created_at) VALUES(?,?,?,?,?)",(learner,event,item,detail,datetime.now().isoformat(timespec="seconds")))

def mark_learned(learner,hanzi):
    with db_conn() as con:
        con.execute("INSERT OR IGNORE INTO learned VALUES(?,?,?)",(learner,hanzi,datetime.now().isoformat(timespec="seconds")))

def get_api_key():
    try: return st.secrets.get("OPENAI_API_KEY", "")
    except Exception: return os.getenv("OPENAI_API_KEY", "")

@st.cache_data(show_spinner=False)
def make_speech(text, voice):
    import edge_tts
    target=AUDIO_DIR/(hashlib.sha256((text+voice).encode()).hexdigest()+".mp3")
    if not target.exists():
        async def create():
            await edge_tts.Communicate(text, voice).save(str(target))
        asyncio.run(create())
    return target.read_bytes()

vocab=load_vocab()
st.markdown('<div class="hero"><h1>🇨🇳 中文会话 · HSK 4–5</h1><p>Luyện nghe · Nói · Hội thoại AI · Theo dõi tiến độ</p></div>',unsafe_allow_html=True)

learner=st.sidebar.text_input("Tên hồ sơ học", value=st.session_state.get("learner","Người học"), help="Dùng tên riêng để phân biệt lịch sử học trên cùng ứng dụng.")
st.session_state.learner=learner.strip() or "Người học"
key=get_api_key()
if not key:
    st.sidebar.warning("Chưa cấu hình OPENAI_API_KEY. Nhận diện giọng nói và AI chat sẽ chưa hoạt động.")

TABS=["📚 Từ vựng","🔊 Phát âm","🎙️ Luyện nói","🤖 AI đồng nghiệp","📈 Tiến độ"]
t1,t2,t3,t4,t5=st.tabs(TABS)

with t1:
    st.subheader("Kho từ vựng")
    c1,c2=st.columns(2)
    with c1: level=st.selectbox("Cấp độ",["Tất cả"]+sorted(vocab.level.unique().tolist()))
    with c2: topic=st.selectbox("Chủ đề",["Tất cả"]+sorted(vocab.topic.unique().tolist()))
    q=st.text_input("Tìm chữ Hán / Pinyin / nghĩa",placeholder="Ví dụ: 沟通 hoặc giao tiếp")
    view=vocab.copy()
    if level!="Tất cả": view=view[view.level==level]
    if topic!="Tất cả": view=view[view.topic==topic]
    if q.strip():
        q=q.lower().strip(); view=view[view.apply(lambda r:any(q in str(r[c]).lower() for c in ["hanzi","pinyin","meaning_vi","example_zh","example_vi"]),axis=1)]
    st.caption(f"{len(view):,} mục từ phù hợp · Tổng kho {len(vocab):,}")
    size=20; pages=max(1,(len(view)+size-1)//size)
    page=st.number_input("Trang",1,pages,1,key="vocab_page")
    for _,r in view.iloc[(page-1)*size:page*size].iterrows():
        with st.container(border=True):
            st.markdown(f'<div class="hanzi">{r.hanzi}</div><div class="py">{r.pinyin} · {r.level}</div>',unsafe_allow_html=True)
            st.write(f"**{r.meaning_vi}** · {r.topic}")
            st.write(r.example_zh); st.caption(r.example_pinyin); st.write(r.example_vi)
            if st.button("✓ Đánh dấu đã học",key="learn_"+str(r.hanzi)):
                mark_learned(learner,r.hanzi); log_event(learner,"learn_word",r.hanzi); st.success("Đã lưu vào tiến độ.")

with t2:
    st.subheader("Phát âm tiếng Trung")
    st.write("Chọn giọng đọc tiếng Trung phổ thông (zh-CN).")
    voice_label=st.radio("Giọng đọc",["Nữ – Xiaoxiao","Nam – Yunxi"],horizontal=True)
    voice="zh-CN-XiaoxiaoNeural" if voice_label.startswith("Nữ") else "zh-CN-YunxiNeural"
    speech_text=st.text_area("Nhập chữ hoặc câu tiếng Trung",value="我们需要确认一下目前的项目进度。",height=100)
    if st.button("🔊 Phát âm",use_container_width=True):
        if speech_text.strip():
            try:
                with st.spinner("Đang tạo giọng đọc..."):
                    audio=make_speech(speech_text.strip(),voice)
                st.audio(audio,format="audio/mp3"); log_event(learner,"tts",speech_text[:120],voice_label)
            except Exception as e: st.error(f"Không tạo được âm thanh. Kiểm tra kết nối mạng hoặc thử lại. Chi tiết: {e}")
    st.caption("Giọng đọc dùng Microsoft Edge Neural TTS qua edge-tts; cần Internet. Đây là giọng tổng hợp, không phải người đọc trực tiếp.")

with t3:
    st.subheader("Luyện nói và nhận diện giọng nói")
    st.write("Đọc câu mẫu hoặc nói tự do bằng tiếng Trung. Cho phép Safari truy cập micro khi được hỏi.")
    prompt=st.selectbox("Câu luyện tập",["请确认一下最新的生产数据。","目前发现产品表面有划伤。","我们需要分析问题的根本原因。","我会跟进这个问题并及时反馈。"])
    st.markdown(f'<div class="hanzi">{prompt}</div>',unsafe_allow_html=True)
    if st.button("🔊 Nghe câu mẫu"):
        try: st.audio(make_speech(prompt,"zh-CN-XiaoxiaoNeural"),format="audio/mp3")
        except Exception as e: st.error(f"Không phát được âm thanh: {e}")
    recording=st.audio_input("Nhấn để ghi âm câu tiếng Trung")
    if recording:
        st.audio(recording)
        if st.button("Nhận diện giọng nói",type="primary"):
            if not key: st.error("Cần cấu hình OPENAI_API_KEY trong Streamlit Secrets để nhận diện giọng nói.")
            else:
                try:
                    from openai import OpenAI
                    client=OpenAI(api_key=key)
                    suffix=".wav"
                    with tempfile.NamedTemporaryFile(delete=False,suffix=suffix) as tmp:
                        tmp.write(recording.getvalue()); tmp_path=tmp.name
                    with open(tmp_path,"rb") as f: result=client.audio.transcriptions.create(model="gpt-4o-mini-transcribe",file=f, language="zh")
                    os.unlink(tmp_path)
                    recognized=result.text
                    st.markdown("**Kết quả nhận diện:**"); st.success(recognized)
                    st.markdown("**Câu mẫu:**"); st.write(prompt)
                    st.info("Đối chiếu nội dung bên trên để tự kiểm tra. Nhận diện chữ không đồng nghĩa với chấm chính xác thanh điệu hoặc phát âm.")
                    log_event(learner,"speech_practice",prompt,recognized)
                except Exception as e: st.error(f"Nhận diện thất bại: {e}")

with t4:
    st.subheader("AI đóng vai đồng nghiệp Trung Quốc")
    role=st.selectbox("Vai trò AI",["Đồng nghiệp Trung Quốc","Trưởng nhóm / quản lý","Kỹ sư R&D","Kỹ sư chất lượng QE/QC","Đối tác trong cuộc họp dự án"])
    scenario=st.selectbox("Tình huống",["Trao đổi tiến độ dự án","Báo cáo lỗi sản phẩm","Điều tra nguyên nhân và biện pháp cải thiện","Thảo luận kế hoạch sản xuất","Làm quen và trò chuyện hàng ngày"])
    level_ai=st.select_slider("Độ khó tiếng Trung",options=["HSK4","HSK4–5","HSK5"],value="HSK4–5")
    if "chat_messages" not in st.session_state: st.session_state.chat_messages=[]
    if st.button("Bắt đầu cuộc hội thoại mới"):
        st.session_state.chat_messages=[]; st.rerun()
    for m in st.session_state.chat_messages:
        with st.chat_message(m["role"]): st.markdown(m["content"])
    user_msg=st.chat_input("Nhập câu trả lời bằng tiếng Trung...")
    if user_msg:
        if not key: st.error("Cần cấu hình OPENAI_API_KEY trong Streamlit Secrets để dùng AI.")
        else:
            st.session_state.chat_messages.append({"role":"user","content":user_msg})
            try:
                from openai import OpenAI
                client=OpenAI(api_key=key)
                system=(f"你是一位真实、友好的中国同事，角色：{role}。场景：{scenario}。学习者水平：{level_ai}。"
                        "请主要用自然、符合中国职场习惯的简体中文交流，每次只问一个问题。"
                        "当学习者回答后，先自然回应，再简短指出一处最重要的语法或用词改进，给出更自然的表达和越南语解释。"
                        "不要一次讲太多，不要假装评估声调，因为这里只收到文字。")
                with st.spinner("AI đang trả lời..."):
                    resp=client.chat.completions.create(model="gpt-4o-mini",messages=[{"role":"system","content":system}]+st.session_state.chat_messages,temperature=0.7)
                answer=resp.choices[0].message.content
                st.session_state.chat_messages.append({"role":"assistant","content":answer})
                log_event(learner,"ai_chat",scenario,user_msg)
                st.rerun()
            except Exception as e: st.error(f"AI chưa phản hồi được: {e}")

with t5:
    st.subheader("Lịch sử và tiến độ học")
    with db_conn() as con:
        learned=pd.read_sql_query("SELECT hanzi,learned_at FROM learned WHERE learner=? ORDER BY learned_at DESC",con,params=(learner,))
        events=pd.read_sql_query("SELECT event,item,detail,created_at FROM events WHERE learner=? ORDER BY created_at DESC LIMIT 100",con,params=(learner,))
    days=events.created_at.str[:10].nunique() if len(events) else 0
    a,b,c=st.columns(3)
    a.metric("Từ đã đánh dấu",len(learned)); b.metric("Ngày có hoạt động",days); c.metric("Hoạt động lưu",len(events))
    if len(learned):
        st.write("**Từ đã học gần đây**"); st.dataframe(learned, use_container_width=True, hide_index=True)
    else: st.info("Chưa có từ nào được đánh dấu đã học.")
    if len(events):
        st.write("**Lịch sử hoạt động gần đây**"); st.dataframe(events, use_container_width=True, hide_index=True)
        st.download_button("Tải lịch sử CSV",events.to_csv(index=False).encode("utf-8-sig"),"learning_history.csv","text/csv")
    st.caption("Lưu ý: SQLite lưu trên ổ đĩa của máy chủ. Streamlit Community Cloud có thể mất dữ liệu khi app khởi động lại hoặc redeploy; muốn lưu dài hạn ổn định cần kết nối Supabase/PostgreSQL.")

st.divider()
st.caption("中文会话 · Bản mở rộng. Không nhập API key trực tiếp vào mã nguồn hoặc GitHub.")
