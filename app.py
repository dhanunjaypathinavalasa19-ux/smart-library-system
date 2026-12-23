import streamlit as st
import requests

st.set_page_config(page_title="Smart Library", page_icon="📚", layout="wide")

st.markdown("""
<style>
.stApp { background: #FFFFFF; }
h1, h2, h3 { color: #222222 !important; }
section[data-testid="stSidebar"] { background-color: #1A1A2E !important; }
section[data-testid="stSidebar"] * { color: white !important; }
.stButton > button {
    background: white !important; color: #2D6A4F !important;
    border: 1px solid #D8E2DC !important; border-radius: 8px !important;
    font-weight: 600 !important; width: auto !important;
}
.card { background: #EEF7F0; padding: 18px; border-radius: 8px; }
.blue-card { background: #E8F4F8; padding: 12px; border-radius: 8px; }
.donut {
    width: 140px; height: 140px; border-radius: 50%;
    background: conic-gradient(#2196F3 0% 40%, #FFC107 40% 55%, #4CAF50 55% 70%, #9C27B0 70% 85%, #FF6B9D 85% 100%);
    display: flex; align-items: center; justify-content: center; margin: auto;
}
.donut-inner { width: 105px; height: 105px; background: white; border-radius: 50%; display: flex; flex-direction: column; align-items: center; justify-content: center; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="background: #F5F0E8; padding: 25px 30px; border-radius: 12px; display:flex; justify-content:space-between; align-items:center;">
<div>
<div style="font-size: 65px; color: #4169E1; font-family: Georgia, serif; line-height: 0.9;">Library</div>
<div style="font-size: 65px; color: #4169E1; font-family: Georgia, serif; font-style: italic; line-height: 0.9;">system</div>
<div style="margin-top:15px; background:#A8DADC; width:90px; height:90px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:35px;">📖</div>
</div>
<div style="font-size: 80px;">📚</div>
<div style="font-size: 80px; text-align:center;">☕<br><span style="font-size:50px;">📚📚📚</span></div>
</div>
""", unsafe_allow_html=True)

st.markdown("### Library Management System")

BASE = "http://127.0.0.1:8000"
try:
    books = requests.get(f"{BASE}/books").json()
except:
    books = []

total = len(books)
issued = len([b for b in books if not b.get("available", True)])
avail = total - issued

menu = st.sidebar.radio("✨ MENU", ["🏠 Home - Dashboard", "➕ Add Book", "👤 Add Member", "📚 My Library", "🔍 Search Book", "💰 Fine Calculator"])
st.sidebar.markdown("---")
st.sidebar.markdown("👨‍🎓 **Dhanunjay**")
st.sidebar.markdown("📍 KPHB, Hyderabad")

if menu == "🏠 Home - Dashboard":
    c1, c2, c3 = st.columns([1.2, 0.8, 1.2])
    with c1:
        st.markdown(f"""
        <div class="card">
        <b>📚 Total Borrowing Book</b>
        <div class="donut" style="margin-top:15px;"><div class="donut-inner"><div style="font-size:38px; font-weight:bold;">{total}</div><div style="font-size:12px; color:grey;">Total Borro...</div></div></div>
        <div style="margin-top:15px; font-size:13px; line-height:1.8;">
        🔵 Normal Books: {len([b for b in books if b.get('book_type','normal')=='normal'])}<br>
        🟡 Reference Books: {len([b for b in books if b.get('book_type')=='reference'])}<br>
        🟢 Rare Books: {len([b for b in books if b.get('book_type')=='rare'])}
        </div>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="blue-card"><b>🍔 Menu</b></div>
        <div style="margin-top:10px; display:flex; flex-direction:column; gap:8px;">
        <span style="border:1px solid #ddd; padding:8px 12px; border-radius:8px;">📘 Books</span>
        <span style="border:1px solid #ddd; padding:8px 12px; border-radius:8px;">👤 Member</span>
        <span style="border:1px solid #ddd; padding:8px 12px; border-radius:8px;">👤 Borrower</span>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="blue-card"><b>⚡ Quick Buttons</b></div>
        <div style="margin-top:10px; display:flex; flex-direction:column; gap:8px;">
        <span style="border:1px solid #ddd; padding:8px 12px; border-radius:8px;">📘 + Add Book</span>
        <span style="border:1px solid #ddd; padding:8px 12px; border-radius:8px;">👤 + Add Member</span>
        <span style="border:1px solid #ddd; padding:8px 12px; border-radius:8px;">👤 + Add Borrower</span>
        </div>
        <div class="blue-card" style="margin-top:15px;"><b>🗄️ Database</b></div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    b1, b2 = st.columns(2)
    with b1:
        st.markdown("<div class='card'><b style='color:#2D6A4F;'>📚 Books</b></div>", unsafe_allow_html=True)
        for b in books:
            st.markdown(f"📖 **{b.get('title','')}** - {b.get('author','')} - [{b.get('book_type','normal')}] - {'✅ Available' if b.get('available', True) else '❌ Issued'}")
        if not books:
            st.info("No Books Yet!")
    with b2:
        st.markdown("<div class='blue-card'><b style='color:#2D6A4F;'>👨‍🎓 Borrower List</b></div>", unsafe_allow_html=True)
        borrowed = [b for b in books if not b.get("available", True)]
        if not borrowed:
            st.info("No Borrowers Yet!")
        for b in borrowed:
            st.markdown(f"👤 **{b.get('issued_to','')}** - 📖 {b.get('title','')} - Due: {b.get('due_date','')}")

    st.markdown("---")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("📚 Total Books", total)
    m2.metric("✅ Available", avail)
    m3.metric("📤 Issued", issued)
    m4.metric("📕 Reference", len([b for b in books if b.get('book_type')=='reference']))

if menu == "➕ Add Book":
    st.subheader("➕ Add New Book")
    title = st.text_input("📖 Book Title")
    author = st.text_input("✍️ Author Name")
    book_type = st.selectbox("📚 Book Type / Department", ["normal", "reference", "rare"])
    st.info(f"Selected: {book_type} - Fine Per Day: {'Rs.5' if book_type=='normal' else 'Rs.10' if book_type=='reference' else 'Rs.20'}")
    if st.button("✨ Add Book"):
        if title and author:
            requests.post(f"{BASE}/add_book?title={title}&author={author}&book_type={book_type}")
            st.success(f"Book Added! 🎉 - {book_type} Department lo ki vellindhi!")
            st.balloons()
        else:
            st.warning("Please Enter Title & Author!")

if menu == "👤 Add Member":
    st.subheader("👤 Add New Member")
    m_name = st.text_input("👤 Member Name")
    m_phone = st.text_input("📞 Phone Number")
    m_id = st.text_input("🪪 Member ID - Ex: M001")
    if st.button("✨ Add Member"):
        if m_name:
            st.success(f"Member Added! 🎉 - {m_name} - ID: {m_id}")
            st.balloons()
        else:
            st.warning("Please Enter Member Name!")

if menu == "📚 My Library":
    st.subheader("📚 All Books")
    for idx, b in enumerate(books):
        is_avail = b.get("available", True)
        c1, c2 = st.columns([3,1])
        c1.markdown(f"**📖 {b.get('title','')}** - ✍️ {b.get('author','')} | 📚 {b.get('book_type','normal')} | {'✅ Available' if is_avail else f'❌ Issued to {b.get('issued_to','')}'}")
        if is_avail:
            s = st.text_input("Student Name", key=f"s_{idx}_{b.get('id')}")
            if c2.button("Issue 📤", key=f"i_{idx}_{b.get('id')}"):
                requests.post(f"{BASE}/issue/{b.get('id')}?student={s}")
                st.rerun()
        else:
            if c2.button("Return 📥", key=f"r_{idx}_{b.get('id')}"):
                res = requests.post(f"{BASE}/return/{b.get('id')}").json()
                st.warning(f"Fine: Rs.{res.get('fine')}")
                st.rerun()

if menu == "🔍 Search Book":
    st.subheader("🔍 Search Book")
    q = st.text_input("Type Book Name...")
    dept = st.selectbox("📚 Filter by Department", ["All", "normal", "reference", "rare"])
    if q or dept != "All":
        found = books
        if dept != "All":
            found = [b for b in found if b.get('book_type','normal') == dept]
        if q:
            found = [b for b in found if q.lower() in b.get('title','').lower() or q.lower() in b.get('author','').lower()]
        if found:
            for b in found:
                st.success(f"📖 {b.get('title','')} - {b.get('author','')} - [{b.get('book_type','normal')}] - {'✅ Available' if b.get('available', True) else '❌ Issued'}")
        else:
            st.error("Book Not Found in this Department!")

if menu == "💰 Fine Calculator":
    st.subheader("💰 Smart Fine Calculator")
    days = st.slider("How Many Days Late?", 0, 60, 0)
    b_type = st.selectbox("Book Type", ["normal", "reference", "rare"])
    if st.button("Calculate Fine"):
        r = requests.get(f"{BASE}/fine?days_late={days}&book_type={b_type}").json()
        if r["fine"] == 0:
            st.success("No Fine! 🎉")
        else:
            st.error(f"💸 Fine: Rs.{r['fine']} - Per Day Rs.{r['rate']}")