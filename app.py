import streamlit as st
import pandas as pd, random, json
from pathlib import Path
from urllib.parse import quote

st.set_page_config(page_title="HSK Master 5500", page_icon="🇨🇳", layout="centered")
st.markdown("""
<style>
.block-container{max-width:900px;padding-top:1rem;padding-bottom:4rem}
.hero{background:linear-gradient(120deg,#991b1b,#ef4444);color:white;padding:22px;border-radius:18px}
.hero h1{color:white;margin:0}.hanzi{font-family:'Noto Sans SC',sans-serif;font-size:3rem;font-weight:700;text-align:center}
.pinyin{text-align:center;color:#dc2626;font-size:1.2rem;font-weight:700}
div[data-testid="stMetric"]{background:var(--secondary-background-color);padding:12px;border-radius:12px}
</style>
""", unsafe_allow_html=True)

SAMPLE = [
["法律","fǎlǜ","danh từ","pháp luật",4],["俩","liǎ","số từ","hai (người)",4],
["印象","yìnxiàng","danh từ","ấn tượng",4],["深","shēn","tính từ","sâu; sâu sắc",4],
["熟悉","shúxī","động từ","quen thuộc; quen biết",4],["不仅","bùjǐn","liên từ","không chỉ",4],
["性格","xìnggé","danh từ","tính cách",4],["开玩笑","kāi wánxiào","động từ","đùa; nói đùa",4],
["从来","cónglái","phó từ","từ trước đến nay",4],["最好","zuìhǎo","phó từ","tốt nhất; nên",4],
["共同","gòngtóng","tính từ","chung; cùng",4],["适合","shìhé","động từ","phù hợp",4],
["幸福","xìngfú","tính từ","hạnh phúc",4],["生活","shēnghuó","danh từ/động từ","cuộc sống; sống",4],
["浪漫","làngmàn","tính từ","lãng mạn",4],["缺点","quēdiǎn","danh từ","khuyết điểm",4],
["接受","jiēshòu","động từ","tiếp nhận; chấp nhận",4],["羡慕","xiànmù","động từ","ngưỡng mộ; ao ước",4],
["即使","jíshǐ","liên từ","ngay cả khi; dù",4],["加班","jiā bān","động từ","làm thêm giờ",4],
["交流","jiāoliú","động từ","giao lưu; trao đổi",4],["理解","lǐjiě","động từ","hiểu; thông cảm",4],
["困难","kùnnan","danh từ/tính từ","khó khăn",4],["能力","nénglì","danh từ","năng lực",4],
["招聘","zhāopìn","động từ","tuyển dụng",4],["负责","fùzé","động từ","phụ trách; chịu trách nhiệm",4],
["安排","ānpái","động từ","sắp xếp",4],["改变","gǎibiàn","động từ","thay đổi",4],
["判断","pànduàn","động từ","phán đoán",4],["准时","zhǔnshí","tính từ","đúng giờ",4],
["提前","tíqián","động từ/phó từ","sớm hơn; làm trước",4],["保证","bǎozhèng","động từ","đảm bảo; cam đoan",4],
["经验","jīngyàn","danh từ","kinh nghiệm",4],["按照","ànzhào","giới từ","theo; căn cứ theo",4],
["顺利","shùnlì","tính từ","thuận lợi",4],["责任","zérèn","danh từ","trách nhiệm",4],
["甚至","shènzhì","phó từ","thậm chí",4],["质量","zhìliàng","danh từ","chất lượng",4],
["考虑","kǎolǜ","động từ","cân nhắc; suy nghĩ",4],["尤其","yóuqí","phó từ","đặc biệt là",4],
["毕竟","bìjìng","phó từ","dù sao; rốt cuộc",5],["悲观","bēiguān","tính từ","bi quan",5],
["编辑","biānjí","động từ/danh từ","biên tập; biên tập viên",5],["表面","biǎomiàn","danh từ","bề mặt; vẻ bề ngoài",5],
["避免","bìmiǎn","động từ","tránh; né tránh",5],["采取","cǎiqǔ","động từ","áp dụng; tiến hành",5],
["产品","chǎnpǐn","danh từ","sản phẩm",5],["成立","chénglì","động từ","thành lập",5],
["持续","chíxù","động từ/tính từ","tiếp tục; liên tục",5],["传播","chuánbō","động từ","truyền bá; lan truyền",5],
["创造","chuàngzào","động từ","sáng tạo",5],["促进","cùjìn","động từ","thúc đẩy; xúc tiến",5],
["存在","cúnzài","động từ","tồn tại",5],["达到","dádào","động từ","đạt tới",5],
["代表","dàibiǎo","danh từ/động từ","đại diện; thay mặt",5],["导致","dǎozhì","động từ","dẫn đến; gây ra",5],
["独立","dúlì","tính từ/động từ","độc lập; tự lập",5],["发表","fābiǎo","động từ","phát biểu; công bố",5],
["反映","fǎnyìng","động từ","phản ánh; phản hồi",5],["分析","fēnxī","động từ","phân tích",5],
["改善","gǎishàn","động từ","cải thiện",5],["概念","gàiniàn","danh từ","khái niệm",5],
["观察","guānchá","động từ","quan sát",5],["国际","guójì","danh từ/tính từ","quốc tế",5],
["合作","hézuò","động từ","hợp tác",5],["后果","hòuguǒ","danh từ","hậu quả",5],
["忽视","hūshì","động từ","coi nhẹ; phớt lờ",5],["基础","jīchǔ","danh từ","nền tảng; cơ sở",5],
["价值","jiàzhí","danh từ","giá trị",5],["解释","jiěshì","động từ","giải thích",5],
["尽快","jǐnkuài","phó từ","càng sớm càng tốt",5],["竞争","jìngzhēng","động từ/danh từ","cạnh tranh",5],
["具体","jùtǐ","tính từ","cụ thể",5],["开发","kāifā","động từ","phát triển; khai thác",5],
["控制","kòngzhì","động từ","kiểm soát",5],["扩大","kuòdà","động từ","mở rộng",5],
["明确","míngquè","tính từ/động từ","rõ ràng; làm rõ",5],["目标","mùbiāo","danh từ","mục tiêu",5],
["取消","qǔxiāo","động từ","hủy bỏ",5],["确认","quèrèn","động từ","xác nhận",5],
["申请","shēnqǐng","động từ/danh từ","xin; đăng ký",5],["实际","shíjì","tính từ","thực tế",5],
["适应","shìyìng","động từ","thích nghi",5],["提高","tígāo","động từ","nâng cao",5],
["提供","tígōng","động từ","cung cấp",5],["条件","tiáojiàn","danh từ","điều kiện",5],
["完成","wánchéng","động từ","hoàn thành",5],["效率","xiàolǜ","danh từ","hiệu suất; hiệu quả",5],
["效果","xiàoguǒ","danh từ","hiệu quả; kết quả",5],["原因","yuányīn","danh từ","nguyên nhân",5],
["增长","zēngzhǎng","động từ","tăng trưởng; gia tăng",5],["证明","zhèngmíng","động từ","chứng minh",5],
["支持","zhīchí","động từ","ủng hộ; hỗ trợ",5],["资料","zīliào","danh từ","tài liệu; tư liệu",5]
]
DATA_FILE = "vocabulary.csv"
if Path(DATA_FILE).exists():
    DEFAULT = pd.read_csv(DATA_FILE, encoding="utf-8-sig")
else:
    DEFAULT = pd.DataFrame(SAMPLE, columns=["hanzi","pinyin","pos","meaning_vi","level"])
    DEFAULT["example_zh"]=""; DEFAULT["example_vi"]=""

def norm(d):
    d=d.copy()
    alias={"word":"hanzi","chinese":"hanzi","meaning":"meaning_vi","definition":"meaning_vi","tiếng việt":"meaning_vi","拼音":"pinyin","生词":"hanzi","解释":"meaning_vi","词性":"pos","từ loại":"pos","hsk":"level"}
    d.columns=[alias.get(str(c).strip().lower(),str(c).strip().lower()) for c in d.columns]
    for c,v in {"hanzi":"","pinyin":"","pos":"","meaning_vi":"","level":4,"example_zh":"","example_vi":""}.items():
        if c not in d: d[c]=v
    d["level"]=pd.to_numeric(d["level"].astype(str).str.extract(r"([45])")[0],errors="coerce").fillna(4).astype(int)
    return d[["hanzi","pinyin","pos","meaning_vi","level","example_zh","example_vi"]].fillna("").drop_duplicates(["hanzi","level"])

def tts(text):
    url="https://translate.google.com/translate_tts?ie=UTF-8&client=tw-ob&tl=zh-CN&q="+quote(text)
    st.markdown(f'<audio controls style="width:100%" src="{url}"></audio>',unsafe_allow_html=True)

for k,v in {"known":[],"again":[],"score":0,"attempts":0,"idx":0}.items():
    if k not in st.session_state: st.session_state[k]=v

st.markdown('<div class="hero"><h1>🇨🇳 HSK Master 5500</h1>HSK 3.0 · 2.600 từ từ PDF của bạn · Tiếng Việt · Flashcard · Kiểm tra · Hội thoại · Nghe nói</div>',unsafe_allow_html=True)
with st.sidebar:
    st.header("Thiết lập")
    levels=st.multiselect("Cấp độ", [4,5], [4,5], format_func=lambda x:f"HSK {x}")
    goal=st.slider("Mục tiêu từ mới/ngày",5,50,20,5)
df=norm(st.session_state.get("custom_df",DEFAULT))
if levels: df=df[df.level.isin(levels)]
if df.empty: st.warning("Không có từ vựng trong bộ lọc."); st.stop()
known=set(st.session_state.known); again=set(st.session_state.again)
m1,m2,m3=st.columns(3); m1.metric("Từ trong bộ lọc",len(df)); m2.metric("Đã nhớ",len(known&set(df.hanzi))); m3.metric("Cần ôn",len(again&set(df.hanzi)))
st.progress(min(len(known&set(df.hanzi))/max(len(df),1),1),text="Tiến độ ghi nhớ")
tabs=st.tabs(["Tổng quan","Từ vựng","Flashcard","Kiểm tra","Hội thoại","Nghe & nói","Tiến độ"])

with tabs[0]:
    st.subheader("Chào mừng đến với HSK Master")
    st.write(f"Mục tiêu hôm nay: **{goal} từ mới**. Học từ mới, ôn flashcard, kiểm tra và luyện phát âm mỗi ngày.")
    a,b=st.columns(2); a.info("**HSK 4:** 600 từ mới; mốc tích lũy 1.200 từ."); b.info("**HSK 5:** 1.300 từ mới; mốc tích lũy 2.500 từ.")
    st.success(f"Đã tích hợp {len(DEFAULT):,} từ từ hai PDF HSK 3.0 bạn cung cấp: HSK 4 (1.000 từ) và HSK 5 (1.600 từ).")
with tabs[1]:
    st.subheader("Từ vựng")
    f=st.file_uploader("Nhập CSV từ vựng",type="csv")
    if f:
        try:
            st.session_state.custom_df=norm(pd.read_csv(f)); st.success(f"Đã nhập {len(st.session_state.custom_df)} từ."); st.rerun()
        except Exception as e: st.error(f"Không đọc được file: {e}")
    q=st.text_input("Tìm chữ Hán / Pinyin / nghĩa tiếng Việt")
    v=df.copy()
    if q: v=v[v.astype(str).apply(lambda col:col.str.contains(q,case=False,regex=False)).any(axis=1)]
    st.dataframe(v.rename(columns={"hanzi":"汉字","pinyin":"Pinyin","pos":"Từ loại","meaning_vi":"Nghĩa tiếng Việt","level":"HSK"}),hide_index=True,use_container_width=True)
    st.download_button("Tải CSV",v.to_csv(index=False).encode("utf-8-sig"),"hsk_vocabulary.csv","text/csv")
with tabs[2]:
    st.subheader("Flashcard")
    pool=df[~df.hanzi.isin(known)].reset_index(drop=True)
    if pool.empty: pool=df.reset_index(drop=True)
    r=pool.iloc[st.session_state.idx%len(pool)]
    st.markdown(f'<div class="hanzi">{r.hanzi}</div><div class="pinyin">{r.pinyin}</div><p style="text-align:center">HSK {r.level} · {r.pos}</p>',unsafe_allow_html=True)
    if st.button("🔊 Nghe phát âm"): tts(r.hanzi)
    if st.toggle("Hiện nghĩa"): st.success(r.meaning_vi)
    c1,c2,c3=st.columns(3)
    if c1.button("Chưa thuộc"): st.session_state.again=list(set(st.session_state.again+[r.hanzi])); st.session_state.idx+=1; st.rerun()
    if c2.button("Đã thuộc"): st.session_state.known=list(set(st.session_state.known+[r.hanzi])); st.session_state.again=[x for x in st.session_state.again if x!=r.hanzi]; st.session_state.idx+=1; st.rerun()
    if c3.button("Tiếp theo"): st.session_state.idx+=1; st.rerun()
with tabs[3]:
    st.subheader("Kiểm tra nhanh")
    if len(df)<4: st.info("Cần tối thiểu 4 từ.")
    else:
        if "question" not in st.session_state: st.session_state.question=None
        if st.button("Tạo câu hỏi") or st.session_state.question is None:
            row=df.sample(1).iloc[0]; wrong=df[df.hanzi.ne(row.hanzi)].sample(3)
            opts=[row.meaning_vi]+wrong.meaning_vi.tolist(); random.shuffle(opts)
            st.session_state.question=(row.to_dict(),opts)
        row,opts=st.session_state.question
        st.markdown(f'<div class="hanzi">{row["hanzi"]}</div><div class="pinyin">{row["pinyin"]}</div>',unsafe_allow_html=True)
        ans=st.radio("Chọn nghĩa đúng",opts,key="answer")
        if st.button("Chấm điểm"):
            st.session_state.attempts+=1
            if ans==row["meaning_vi"]:
                st.session_state.score+=1; st.session_state.known=list(set(st.session_state.known+[row["hanzi"]])); st.success("Chính xác!")
            else:
                st.session_state.again=list(set(st.session_state.again+[row["hanzi"]])); st.error("Đáp án: "+row["meaning_vi"])
        st.metric("Điểm",f'{st.session_state.score}/{st.session_state.attempts}')
with tabs[4]:
    st.subheader("Hội thoại thực tế")
    scenarios={
    "Công việc":["A：你最近工作忙吗？","B：挺忙的，最近项目很多。","A：你打算什么时候休息？","B：我准备周末好好放松一下。"],
    "Chất lượng sản phẩm":["A：这个产品的质量怎么样？","B：质量不错，而且价格也合理。","A：如果有问题，可以退换吗？","B：当然可以，我们会负责处理。"],
    "Phỏng vấn":["A：你为什么想申请这个职位？","B：因为这个工作符合我的专业和经验。","A：你觉得自己的优点是什么？","B：我做事认真，也很有责任心。"]}
    name=st.selectbox("Chủ đề",list(scenarios))
    translations={"Công việc":["Gần đây công việc bạn bận không?","Khá bận, gần đây có nhiều dự án.","Bạn định khi nào nghỉ?","Tôi định cuối tuần thư giãn."],
    "Chất lượng sản phẩm":["Chất lượng sản phẩm này thế nào?","Chất lượng tốt, giá cũng hợp lý.","Nếu có vấn đề có thể đổi trả không?","Tất nhiên, chúng tôi sẽ xử lý."],
    "Phỏng vấn":["Tại sao bạn muốn ứng tuyển vị trí này?","Vì công việc phù hợp chuyên môn và kinh nghiệm.","Bạn nghĩ ưu điểm của mình là gì?","Tôi làm việc nghiêm túc và có trách nhiệm."]}
    for i,line in enumerate(scenarios[name]):
        st.write("**"+line+"**"); st.caption(translations[name][i])
        if st.button("🔊 Nghe",key=f"dlg{name}{i}"): tts(line.split("：",1)[-1])
with tabs[5]:
    st.subheader("Luyện nghe & nói")
    word=st.selectbox("Chọn từ",df.hanzi.tolist())
    row=df[df.hanzi.eq(word)].iloc[0]
    st.markdown(f'<div class="hanzi">{row.hanzi}</div><div class="pinyin">{row.pinyin}</div><p style="text-align:center">{row.meaning_vi}</p>',unsafe_allow_html=True)
    if st.button("▶ Phát âm"): tts(row.hanzi)
    try:
        from streamlit_mic_recorder import mic_recorder
        audio=mic_recorder(start_prompt="🎙 Bắt đầu ghi âm",stop_prompt="Dừng ghi âm",key="mic")
        if audio: st.audio(audio["bytes"],format="audio/wav"); st.caption("Nghe lại bản ghi và so sánh với phát âm mẫu.")
    except Exception: st.info("Microphone yêu cầu cài streamlit-mic-recorder theo requirements.txt.")
    st.warning("Bản MVP có TTS và ghi âm tự nghe lại; chưa tự động chấm điểm thanh điệu.")
with tabs[6]:
    st.subheader("Tiến độ & sao lưu")
    st.metric("Số câu đã làm",st.session_state.attempts)
    st.metric("Tỷ lệ đúng",f'{100*st.session_state.score/max(st.session_state.attempts,1):.0f}%')
    review=df[df.hanzi.isin(again)]
    st.write("Từ cần ôn"); st.dataframe(review[["hanzi","pinyin","meaning_vi","level"]],hide_index=True,use_container_width=True)
    backup={"known":st.session_state.known,"again":st.session_state.again,"score":st.session_state.score,"attempts":st.session_state.attempts}
    st.download_button("Tải backup tiến độ",json.dumps(backup,ensure_ascii=False,indent=2),"hsk_progress.json")
    f2=st.file_uploader("Khôi phục backup JSON",type="json")
    if f2:
        try:
            p=json.load(f2)
            for k in ["known","again","score","attempts"]: st.session_state[k]=p.get(k,[] if k in ["known","again"] else 0)
            st.success("Đã khôi phục"); st.rerun()
        except Exception as e: st.error(str(e))
st.caption("HSK Master 5500 · Streamlit MVP · Tiến độ phiên có thể mất khi Cloud khởi động lại, hãy backup JSON.")
