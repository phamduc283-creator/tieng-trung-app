import streamlit as st
import pandas as pd
from pathlib import Path
import random

st.set_page_config(page_title="中文会话 HSK4–5", page_icon="🇨🇳", layout="centered")
st.markdown("""
<style>
.block-container{max-width:850px;padding:1rem .8rem 3rem}
.hero{background:linear-gradient(135deg,#173f37,#28745e);padding:1.2rem;border-radius:18px;color:white}
.hero h1{color:white;margin:0;font-size:1.8rem}.hero p{color:#d8eee5;margin:.35rem 0 0}
.hanzi{font-size:2rem;font-weight:750;line-height:1.35}.py{color:#138566;font-weight:650}
div.stButton>button{min-height:2.7rem;border-radius:12px}
</style>
""",unsafe_allow_html=True)

DATA = Path(__file__).parent / "vocab.csv"
REQUIRED = ["hanzi","pinyin","meaning_vi","level","topic","example_zh","example_pinyin","example_vi"]

@st.cache_data
def load_vocab():
    df = pd.read_csv(DATA, dtype=str).fillna("")
    for col in REQUIRED:
        if col not in df.columns: df[col] = ""
    df = df.drop_duplicates(subset=["hanzi"], keep="first")
    return df

df = load_vocab()
st.markdown('<div class="hero"><h1>🇨🇳 中文会话 · HSK 4–5</h1><p>Học từ vựng có ngữ cảnh · Giao tiếp tự nhiên · Tối ưu iPhone</p></div>',unsafe_allow_html=True)
st.caption(f"Kho hiện có: {len(df):,} mục từ · Có thể mở rộng lên 10.000+ mục bằng cách bổ sung CSV.")

tab1,tab2,tab3,tab4 = st.tabs(["📚 Từ vựng","🧠 Ôn tập","💬 Hội thoại","📈 Tiến độ"])
with tab1:
    a,b=st.columns(2)
    with a: level=st.selectbox("Cấp độ",["Tất cả"]+sorted(df.level.unique().tolist()))
    with b: topic=st.selectbox("Chủ đề",["Tất cả"]+sorted(df.topic.unique().tolist()))
    query=st.text_input("Tìm chữ Hán / Pinyin / nghĩa tiếng Việt",placeholder="Ví dụ: 沟通 hoặc giao tiếp")
    view=df.copy()
    if level!="Tất cả": view=view[view.level==level]
    if topic!="Tất cả": view=view[view.topic==topic]
    if query.strip():
        q=query.strip().lower()
        view=view[view.apply(lambda r:any(q in str(r[c]).lower() for c in ["hanzi","pinyin","meaning_vi","example_zh","example_vi"]),axis=1)]
    st.write(f"**Tìm thấy {len(view):,} mục từ**")
    page_size=20
    pages=max(1,(len(view)+page_size-1)//page_size)
    page=st.number_input("Trang",min_value=1,max_value=pages,value=1,step=1)
    start=(page-1)*page_size
    for _,r in view.iloc[start:start+page_size].iterrows():
        with st.container(border=True):
            st.markdown(f'<div class="hanzi">{r.hanzi}</div><div class="py">{r.pinyin} · {r.level}</div>',unsafe_allow_html=True)
            st.markdown(f"**{r.meaning_vi}** · {r.topic}")
            st.markdown(f"**Ví dụ:** {r.example_zh}")
            st.caption(f"{r.example_pinyin}")
            st.write(r.example_vi)

with tab2:
    st.subheader("Flashcard ngẫu nhiên")
    if "card_index" not in st.session_state: st.session_state.card_index=0
    if "known" not in st.session_state: st.session_state.known=[]
    if len(df):
        r=df.iloc[st.session_state.card_index % len(df)]
        st.caption(f"Thẻ {(st.session_state.card_index % len(df))+1} / {len(df)}")
        with st.container(border=True):
            st.markdown(f'<div class="hanzi" style="text-align:center">{r.hanzi}</div>',unsafe_allow_html=True)
            st.markdown(f'<div class="py" style="text-align:center">{r.pinyin}</div>',unsafe_allow_html=True)
            if st.toggle("Hiện nghĩa và ví dụ",key=f"reveal_{st.session_state.card_index}"):
                st.markdown(f"**{r.meaning_vi}**")
                st.write(r.example_zh)
                st.caption(r.example_pinyin)
                st.write(r.example_vi)
        c1,c2=st.columns(2)
        with c1:
            if st.button("Chưa thuộc",use_container_width=True):
                st.session_state.card_index+=1; st.rerun()
        with c2:
            if st.button("Đã thuộc ✓",use_container_width=True):
                st.session_state.known.append(r.hanzi); st.session_state.card_index+=1; st.rerun()
        st.caption(f"Đã đánh dấu thuộc trong phiên này: {len(set(st.session_state.known))} từ")
    else: st.info("Chưa có dữ liệu từ vựng.")

with tab3:
    dialogues={
    "Làm quen": [("你好，最近怎么样？","Nǐ hǎo, zuìjìn zěnmeyàng?","Chào bạn, gần đây thế nào?"),("最近工作比较忙，不过一切顺利。","Zuìjìn gōngzuò bǐjiào máng, búguò yíqiè shùnlì.","Gần đây công việc khá bận, nhưng mọi thứ vẫn thuận lợi."),("有时间的话，我们可以一起喝咖啡。","Yǒu shíjiān de huà, wǒmen kěyǐ yìqǐ hē kāfēi.","Nếu có thời gian, chúng ta có thể cùng uống cà phê.")],
    "Trao đổi công việc": [("我想跟你确认一下项目进度。","Wǒ xiǎng gēn nǐ quèrèn yíxià xiàngmù jìndù.","Tôi muốn xác nhận với bạn về tiến độ dự án."),("目前进展正常，但是还有一个问题需要处理。","Mùqián jìnzhǎn zhèngcháng, dànshì hái yǒu yí ge wèntí xūyào chǔlǐ.","Hiện tại tiến triển bình thường, nhưng vẫn còn một vấn đề cần xử lý."),("好的，我会及时跟进并反馈结果。","Hǎo de, wǒ huì jíshí gēnjìn bìng fǎnkuì jiéguǒ.","Được, tôi sẽ theo dõi và phản hồi kết quả kịp thời.")],
    "Báo cáo lỗi sản xuất": [("目前发现产品表面有划伤。","Mùqián fāxiàn chǎnpǐn biǎomiàn yǒu huáshāng.","Hiện tại phát hiện bề mặt sản phẩm có vết xước."),("影响范围确认了吗？","Yǐngxiǎng fànwéi quèrèn le ma?","Phạm vi ảnh hưởng đã được xác nhận chưa?"),("我们还在调查原因，确认后会马上通知你。","Wǒmen hái zài diàochá yuányīn, quèrèn hòu huì mǎshàng tōngzhī nǐ.","Chúng tôi vẫn đang điều tra nguyên nhân, sau khi xác nhận sẽ thông báo ngay cho bạn.")],
    "Họp và thống nhất": [("我建议先处理影响交期的问题。","Wǒ jiànyì xiān chǔlǐ yǐngxiǎng jiāoqī de wèntí.","Tôi đề nghị xử lý trước vấn đề ảnh hưởng thời hạn giao hàng."),("我同意这个建议。具体负责人是谁？","Wǒ tóngyì zhège jiànyì. Jùtǐ fùzérén shì shéi?","Tôi đồng ý đề xuất này. Người phụ trách cụ thể là ai?"),("由我负责，完成后我会更新状态。","Yóu wǒ fùzé, wánchéng hòu wǒ huì gēngxīn zhuàngtài.","Tôi phụ trách, sau khi hoàn thành tôi sẽ cập nhật trạng thái.")]}
    }
    choice=st.selectbox("Chọn tình huống",list(dialogues))
    showpy=st.toggle("Hiện Pinyin",True); showvi=st.toggle("Hiện tiếng Việt",True)
    for i,(zh,py,vi) in enumerate(dialogues[choice]):
        with st.container(border=True):
            st.markdown(f"**{i+1}. {zh}**")
            if showpy: st.markdown(f'<div class="py">{py}</div>',unsafe_allow_html=True)
            if showvi: st.write(vi)

with tab4:
    st.subheader("Tổng quan kho học")
    st.metric("Tổng số mục từ",f"{len(df):,}")
    st.metric("Đã đánh dấu thuộc (phiên hiện tại)",len(set(st.session_state.get("known",[]))))
    st.info("Bản hiện tại lưu trạng thái trong phiên trình duyệt. Để đồng bộ lâu dài giữa các thiết bị, cần bổ sung đăng nhập và cơ sở dữ liệu.")

with st.expander("Cách bổ sung dữ liệu để đạt 10.000 từ"):
    st.write("Thêm các dòng mới vào vocab.csv. Không dùng mục từ trùng chữ Hán. Mỗi dòng cần đủ 8 cột: hanzi, pinyin, meaning_vi, level, topic, example_zh, example_pinyin, example_vi.")
    st.download_button("Tải mẫu CSV",data=pd.DataFrame(columns=REQUIRED).to_csv(index=False).encode("utf-8-sig"),file_name="vocab_template.csv",mime="text/csv")
st.divider()
st.caption("Lưu ý: nhãn HSK trong dữ liệu là phân loại học tập; mục 'Chuyên ngành' không thuộc danh sách HSK chính thức.")
