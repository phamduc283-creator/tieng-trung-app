import streamlit as st
import random
import json
from pathlib import Path

st.set_page_config(page_title="中文工作站", page_icon="🇨🇳", layout="centered")

WORDS = [
    {"hanzi":"你好","pinyin":"Nǐ hǎo","meaning":"Xin chào","example":"你好！今天工作怎么样？","translation":"Xin chào! Hôm nay công việc thế nào?","topic":"Chào hỏi"},
    {"hanzi":"谢谢","pinyin":"Xièxie","meaning":"Cảm ơn","example":"谢谢你的帮助。","translation":"Cảm ơn sự giúp đỡ của bạn.","topic":"Chào hỏi"},
    {"hanzi":"请问","pinyin":"Qǐngwèn","meaning":"Cho tôi hỏi","example":"请问，这个怎么操作？","translation":"Cho tôi hỏi, cái này thao tác thế nào?","topic":"Giao tiếp"},
    {"hanzi":"我明白了","pinyin":"Wǒ míngbai le","meaning":"Tôi hiểu rồi","example":"好的，我明白了。","translation":"Được, tôi hiểu rồi.","topic":"Giao tiếp"},
    {"hanzi":"我不太明白","pinyin":"Wǒ bú tài míngbai","meaning":"Tôi chưa hiểu lắm","example":"不好意思，我不太明白。","translation":"Xin lỗi, tôi chưa hiểu lắm.","topic":"Giao tiếp"},
    {"hanzi":"请再说一遍","pinyin":"Qǐng zài shuō yí biàn","meaning":"Vui lòng nói lại một lần nữa","example":"请再说一遍，可以吗？","translation":"Bạn có thể vui lòng nói lại một lần nữa không?","topic":"Giao tiếp"},
    {"hanzi":"慢一点","pinyin":"Màn yìdiǎn","meaning":"Chậm hơn một chút","example":"请说慢一点。","translation":"Vui lòng nói chậm hơn một chút.","topic":"Giao tiếp"},
    {"hanzi":"现在","pinyin":"Xiànzài","meaning":"Bây giờ / hiện tại","example":"现在可以开始吗？","translation":"Bây giờ có thể bắt đầu chưa?","topic":"Thời gian"},
    {"hanzi":"马上","pinyin":"Mǎshàng","meaning":"Ngay lập tức / sắp","example":"我马上处理。","translation":"Tôi sẽ xử lý ngay.","topic":"Thời gian"},
    {"hanzi":"问题","pinyin":"Wèntí","meaning":"Vấn đề","example":"这个产品有问题。","translation":"Sản phẩm này có vấn đề.","topic":"Chất lượng"},
    {"hanzi":"不良品","pinyin":"Bùliángpǐn","meaning":"Hàng lỗi / sản phẩm không đạt","example":"这里发现了不良品。","translation":"Ở đây phát hiện sản phẩm lỗi.","topic":"Chất lượng"},
    {"hanzi":"检查","pinyin":"Jiǎnchá","meaning":"Kiểm tra","example":"请检查这个位置。","translation":"Vui lòng kiểm tra vị trí này.","topic":"Chất lượng"},
    {"hanzi":"确认","pinyin":"Quèrèn","meaning":"Xác nhận","example":"请帮忙确认一下。","translation":"Vui lòng hỗ trợ xác nhận.","topic":"Công việc"},
    {"hanzi":"生产线","pinyin":"Shēngchǎnxiàn","meaning":"Dây chuyền sản xuất","example":"生产线现在正常吗？","translation":"Dây chuyền sản xuất hiện tại bình thường không?","topic":"Nhà máy"},
    {"hanzi":"设备","pinyin":"Shèbèi","meaning":"Thiết bị / máy móc","example":"设备出了什么问题？","translation":"Thiết bị gặp vấn đề gì?","topic":"Nhà máy"},
    {"hanzi":"工程师","pinyin":"Gōngchéngshī","meaning":"Kỹ sư","example":"请联系工程师。","translation":"Vui lòng liên hệ kỹ sư.","topic":"Nhà máy"},
    {"hanzi":"样品","pinyin":"Yàngpǐn","meaning":"Mẫu","example":"这是新的样品。","translation":"Đây là mẫu mới.","topic":"Công việc"},
    {"hanzi":"报告","pinyin":"Bàogào","meaning":"Báo cáo","example":"我会发送报告。","translation":"Tôi sẽ gửi báo cáo.","topic":"Công việc"},
    {"hanzi":"什么时候","pinyin":"Shénme shíhou","meaning":"Khi nào","example":"什么时候可以完成？","translation":"Khi nào có thể hoàn thành?","topic":"Thời gian"},
    {"hanzi":"今天","pinyin":"Jīntiān","meaning":"Hôm nay","example":"今天需要开会吗？","translation":"Hôm nay có cần họp không?","topic":"Thời gian"},
]

QUIZ = [
    ("你好", "Xin chào", ["Cảm ơn", "Xin chào", "Tạm biệt", "Xin lỗi"]),
    ("检查", "Kiểm tra", ["Sản xuất", "Báo cáo", "Kiểm tra", "Thiết bị"]),
    ("不良品", "Hàng lỗi / sản phẩm không đạt", ["Hàng lỗi / sản phẩm không đạt", "Sản phẩm mới", "Dây chuyền", "Bản vẽ"]),
    ("工程师", "Kỹ sư", ["Quản lý", "Đồng nghiệp", "Kỹ sư", "Khách hàng"]),
    ("请再说一遍", "Vui lòng nói lại một lần nữa", ["Tôi hiểu rồi", "Vui lòng nói lại một lần nữa", "Chờ một chút", "Tôi sẽ xử lý"]),
    ("设备", "Thiết bị / máy móc", ["Thiết bị / máy móc", "Vấn đề", "Mẫu", "Báo cáo"]),
    ("确认", "Xác nhận", ["Kiểm tra", "Xác nhận", "Hoàn thành", "Bắt đầu"]),
]

def init_state():
    st.session_state.setdefault("learned", [])
    st.session_state.setdefault("card_index", 0)
    st.session_state.setdefault("show_answer", False)
    st.session_state.setdefault("quiz_index", 0)
    st.session_state.setdefault("score", 0)
    st.session_state.setdefault("answered", False)
    st.session_state.setdefault("quiz_feedback", "")
    st.session_state.setdefault("quiz_options", [])

init_state()

st.markdown("""
<style>
.block-container {max-width: 760px; padding-top: 1.2rem; padding-bottom: 3rem;}
.big-hanzi {font-size: clamp(2.8rem, 13vw, 4.5rem); font-weight: 750; text-align:center; line-height:1.25;}
.pinyin {font-size:1.35rem; text-align:center; color:#16866b; font-weight:650;}
.meaning {font-size:1.2rem; text-align:center; margin:.5rem 0 1rem;}
div.stButton > button {width:100%; min-height:2.8rem; border-radius:12px;}
.small-note {color: #777; font-size:.88rem;}
</style>
""", unsafe_allow_html=True)

st.title("🇨🇳 中文工作站")
st.caption("Học tiếng Trung từ con số 0 · Giao tiếp trong môi trường nhà máy")

with st.sidebar:
    st.header("📍 Tiến độ học")
    st.metric("Từ đã đánh dấu học", f"{len(st.session_state.learned)}/{len(WORDS)}")
    st.progress(len(st.session_state.learned) / len(WORDS))
    st.caption("Mẹo: học 5–10 từ mỗi ngày, đọc to Pinyin và câu ví dụ.")
    st.divider()
    st.markdown("**Lộ trình đề xuất**")
    st.write("1. Chào hỏi và giao tiếp cơ bản")
    st.write("2. Hỏi lại khi chưa hiểu")
    st.write("3. Từ vựng nhà máy và chất lượng")
    st.write("4. Trao đổi công việc và báo cáo")

tab1, tab2, tab3, tab4 = st.tabs(["📚 Từ vựng", "🃏 Flashcard", "✍️ Kiểm tra", "💬 Hội thoại"])

with tab1:
    st.subheader("Từ vựng theo chủ đề")
    topics = ["Tất cả"] + sorted(set(w["topic"] for w in WORDS))
    topic = st.selectbox("Chọn chủ đề", topics)
    search = st.text_input("Tìm từ tiếng Trung hoặc nghĩa tiếng Việt", placeholder="Ví dụ: kiểm tra, 设备...")
    filtered = [w for w in WORDS if (topic == "Tất cả" or w["topic"] == topic)]
    if search.strip():
        q = search.strip().lower()
        filtered = [w for w in filtered if q in w["hanzi"].lower() or q in w["pinyin"].lower() or q in w["meaning"].lower()]
    st.caption(f"Có {len(filtered)} từ")
    for w in filtered:
        with st.container(border=True):
            st.markdown(f"<div class='big-hanzi'>{w['hanzi']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='pinyin'>{w['pinyin']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='meaning'>{w['meaning']}</div>", unsafe_allow_html=True)
            st.write(f"**Ví dụ:** {w['example']}")
            st.caption(w["translation"])
            if w["hanzi"] in st.session_state.learned:
                st.button("✓ Đã học", key=f"done_{w['hanzi']}", disabled=True)
            elif st.button("Đánh dấu đã học", key=f"learn_{w['hanzi']}"):
                st.session_state.learned.append(w["hanzi"])
                st.rerun()

with tab2:
    st.subheader("Flashcard – ghi nhớ từ vựng")
    idx = st.session_state.card_index % len(WORDS)
    w = WORDS[idx]
    st.caption(f"Thẻ {idx+1}/{len(WORDS)} · {w['topic']}")
    with st.container(border=True):
        st.markdown(f"<div class='big-hanzi'>{w['hanzi']}</div>", unsafe_allow_html=True)
        if st.session_state.show_answer:
            st.markdown(f"<div class='pinyin'>{w['pinyin']}</div>", unsafe_allow_html=True)
            st.markdown(f"<div class='meaning'>{w['meaning']}</div>", unsafe_allow_html=True)
            st.write(f"**Ví dụ:** {w['example']}")
            st.caption(w["translation"])
        else:
            st.info("Hãy thử nhớ nghĩa và cách đọc trước khi lật thẻ.")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("👁️ Lật thẻ"):
            st.session_state.show_answer = not st.session_state.show_answer
            st.rerun()
    with c2:
        if st.button("Thẻ tiếp theo ➜"):
            st.session_state.card_index = (idx + 1) % len(WORDS)
            st.session_state.show_answer = False
            st.rerun()
    if st.button("✓ Đánh dấu từ này đã học"):
        if w["hanzi"] not in st.session_state.learned:
            st.session_state.learned.append(w["hanzi"])
        st.session_state.card_index = (idx + 1) % len(WORDS)
        st.session_state.show_answer = False
        st.rerun()

with tab3:
    st.subheader("Kiểm tra nhanh")
    st.write("Chọn nghĩa tiếng Việt đúng của từ tiếng Trung.")
    qi = st.session_state.quiz_index % len(QUIZ)
    hanzi, answer, options = QUIZ[qi]
    st.markdown(f"<div class='big-hanzi'>{hanzi}</div>", unsafe_allow_html=True)
    if not st.session_state.quiz_options:
        st.session_state.quiz_options = random.sample(options, len(options))
    choice = st.radio("Nghĩa của từ là:", st.session_state.quiz_options, key=f"choice_{qi}")
    if not st.session_state.answered:
        if st.button("Kiểm tra đáp án"):
            if choice == answer:
                st.session_state.score += 1
                st.session_state.quiz_feedback = "✅ Chính xác! Làm tốt lắm."
            else:
                st.session_state.quiz_feedback = f"❌ Chưa đúng. Đáp án: {answer}"
            st.session_state.answered = True
            st.rerun()
    else:
        st.success(st.session_state.quiz_feedback) if "Chính xác" in st.session_state.quiz_feedback else st.warning(st.session_state.quiz_feedback)
        if st.button("Câu tiếp theo"):
            st.session_state.quiz_index += 1
            st.session_state.answered = False
            st.session_state.quiz_feedback = ""
            st.session_state.quiz_options = []
            st.rerun()
    st.caption(f"Điểm đúng tích lũy trong phiên này: {st.session_state.score}")

with tab4:
    st.subheader("Hội thoại tại nhà máy")
    dialogues = [
        ("A: 你好！", "A: Xin chào!"),
        ("B: 你好！请问，你是工程师吗？", "B: Xin chào! Cho hỏi, bạn là kỹ sư phải không?"),
        ("A: 是的。有什么问题？", "A: Đúng vậy. Có vấn đề gì?"),
        ("B: 这里发现了不良品，请帮忙检查一下。", "B: Ở đây phát hiện sản phẩm lỗi, vui lòng hỗ trợ kiểm tra."),
        ("A: 好的，我马上处理。", "A: Được, tôi sẽ xử lý ngay."),
        ("B: 谢谢！", "B: Cảm ơn!"),
    ]
    for i, (cn, vi) in enumerate(dialogues):
        with st.container(border=True):
            st.markdown(f"**{cn}**")
            st.write(vi)
    st.info("Mẫu câu hữu ích: 不好意思，我的中文不太好。 — Xin lỗi, tiếng Trung của tôi chưa tốt lắm.")

st.divider()
st.caption("Bản khởi đầu 1.0 · Nội dung dùng tiếng Trung giản thể. Phần phát âm âm thanh trực tiếp có thể bổ sung ở phiên bản tiếp theo.")
