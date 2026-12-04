
import streamlit as st

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="BITS Pilani WILP | Campus AI Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* PAGE BACKGROUND */
.stApp {
    background: #f3f6fb;
    color: #263445;
    font-family: "Segoe UI", Arial, sans-serif;
}

/* MAIN PAGE SPACING */
[data-testid="stMainBlockContainer"] {
    max-width: 1600px;
    padding: 0.45rem 1.1rem 0.35rem 1.1rem !important;
}

/* HIDE DEFAULT STREAMLIT HEADER AND FOOTER */
#MainMenu, footer {
    visibility: hidden;
}

header {
    height: 0;
    visibility: hidden;
}

/* COMPACT VERTICAL SPACING */
div[data-testid="stVerticalBlock"] {
    gap: 0.35rem;
}

.stMarkdown {
    margin-bottom: 0 !important;
}

hr {
    margin: 0.25rem 0 !important;
    border-color: #dce5ef;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #002b55, #004d7a);
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 1rem;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.25);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-size: 12px;
}

/* HEADINGS */
h1, h2, h3, h4 {
    color: #003b70;
    font-weight: 500;
}

h1 {
    font-size: 1.15rem !important;
    line-height: 0.35 !important;
    margin: 0 !important;
}

h2 {
    font-size: 1rem !important;
    margin: 0 !important;
}

h3 {
    font-size: 0.80rem !important;
    margin: 0 !important;
}

/* TOP HEADER CONTAINER */
div[data-testid="stVerticalBlockBorderWrapper"]:has(h1) {
    background: linear-gradient(110deg, #002b55, #075b91) !important;
    border: none !important;
    border-radius: 10px;
    padding: 0.65rem 1rem !important;
    min-height: 92px;
    box-shadow: 0 3px 9px rgba(0,0,0,0.08);
    margin-bottom: 0.25rem;
}

/* HEADER TITLE AND SUBTITLE */
div[data-testid="stVerticalBlockBorderWrapper"]:has(h1) h1 {
    color: #ffffff !important;
    font-size: 24px !important;
    line-height: 1.4 !important;
    margin: 0 0 4px 0 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"]:has(h1) [data-testid="stCaptionContainer"] {
    color: #e5f1ff !important;
    font-size: 11px !important;
    line-height: 1.4 !important;
}

/* NORMAL CONTENT CARDS */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border: 1px solid #e1e8f0;
    border-radius: 9px;
    padding: 0.45rem 0.65rem !important;
    box-shadow: 0 2px 6px rgba(0,0,0,0.035);
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e1e8f0;
    border-bottom: 3px solid #0876c9;
    border-radius: 8px;
    padding: 7px 10px;
}

div[data-testid="stMetricLabel"] {
    font-size: 12 px;
    color: #718096;
}

div[data-testid="stMetricValue"] {
    font-size: 19px;
    color: #004b87;
    font-weight: 750;
}

/* CONTENT TEXT */
.main p {
    font-size: 12px;
    line-height: 1.4;
    margin-bottom: 2px;
}

[data-testid="stCaptionContainer"] {
    font-size: 12px;
    line-height: 1.3;
}

/* SECTION TITLES */
.section-heading {
    font-size: 12px;
    font-weight: 400;
    color: #003b70;

}

.st-emotion-cache-15ialw p {
    word-break: break-word;
    margin-top: 0px;
    margin-left: 0px;
    margin-right: 0px;
    font-size: 11px;
}
/* BUTTONS */
.stButton button {
    background: #0055a4;
    color: white;
    border: none;
    border-radius: 6px;
    font-size: 11px;
}

.stButton button:hover {
    background: #003b70;
    color: white;
}

/* CHAT */
[data-testid="stChatMessage"] {
    padding: 0.25rem 0.4rem;
}

[data-testid="stChatInput"] {
    border-radius: 8px;
}

/* FOOTER */
.footer-text {
    color: #64748b;
    font-size: 12px;
    text-align: center;
}

/* RESPONSIVE */
@media(max-width: 768px) {
    [data-testid="stMainBlockContainer"] {
        padding: 0.35rem 0.5rem !important;
    }
}
/* =================================
   COMPACT FONT SIZES
================================= */

/* Main section headings */
.main h1 {
    font-size: 20px !important;
}

.main h2 {
    font-size: 16px !important;
}

.main h3 {
    font-size: 13px !important;
}

/* Header */
div[data-testid="stVerticalBlockBorderWrapper"]:has(h1) h1 {
    font-size: 21px !important;
    line-height: 1.3 !important;
}

div[data-testid="stVerticalBlockBorderWrapper"]:has(h1) [data-testid="stCaptionContainer"] {
    font-size: 10px !important;
}

/* Normal text */
.main p,
.main li {
    font-size: 10px !important;
    line-height: 1.3 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    font-size: 9px !important;
}

/* Metrics */
[data-testid="stMetricLabel"] {
    font-size: 9px !important;
}

[data-testid="stMetricValue"] {
    font-size: 16px !important;
}

/* Sidebar */
[data-testid="stSidebar"] h1 {
    font-size: 19px !important;
}

[data-testid="stSidebar"] h2 {
    font-size: 15px !important;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    font-size: 11px !important;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. SIDEBAR
# =====================================================

with st.sidebar:

    st.image(
        "https://upload.wikimedia.org/wikipedia/en/d/d3/BITS_Pilani-Logo.svg",
        width=95
    )

    st.subheader("BITS PILANI WILP")
    st.caption("Campus AI Dashboard")

    st.divider()

    st.markdown("**MAIN NAVIGATION**")

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "🤖 AI Information",
            "📅 Events",
            "⭐ Recommendations",
            "💬 Chat Assistant"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**STUDENT DETAILS**")
    st.write("Amit Kumar")
    st.caption("Student ID: 2025AA05996")

    st.divider()

    st.markdown("**TECHNOLOGIES**")
    st.caption("✓ MiniLM")
    st.caption("✓ FAISS")
    st.caption("✓ SQLite")
    st.caption("✓ Streamlit")

    st.divider()
    st.caption("Academic AI & ML Project")


# =====================================================
# 4. TOP HEADER
# =====================================================

with st.container(border=True):

    st.title("🎓 BITS Pilani WILP")

    st.caption(
        "Campus Event Discovery Chatbot | "
        "Artificial Intelligence & Machine Learning Powered "
        "Event Discovery System"
    )


# =====================================================
# 5. SYSTEM OVERVIEW
# =====================================================

st.markdown(
    '<p class="section-heading">📊 SYSTEM OVERVIEW</p>',
    unsafe_allow_html=True
)

m1, m2, m3, m4 = st.columns(4, gap="small")

with m1:
    st.metric("Total Events", "40")

with m2:
    st.metric("AI Model", "MiniLM")

with m3:
    st.metric("Search Engine", "FAISS")

with m4:
    st.metric("Memory", "SQLite")


# =====================================================
# 6. INTELLIGENCE & TECHNOLOGY
# =====================================================

st.markdown(
    '<p class="section-heading">🧠 INTELLIGENCE & TECHNOLOGY</p>',
    unsafe_allow_html=True
)
c1, c2 = st.columns(2, gap="small")
with c1:
   with st.container(border=True):

        st.subheader("🤖 Artificial Intelligence")

        st.write(
            "Understands student queries and helps "
            "students discover campus events through "
            "natural language conversations."
        )

        st.caption(
            "NLP • Semantic Search • Conversational AI"
        )
        st.subheader("🧠 Machine Learning") 
        st.write(
            "Identifies similar events using embeddings "
            "and supports relevant event recommendations."
        )
        st.caption(
            "Sentence Embeddings • Similarity Matching"
        )
with c2:
    with st.container(border=True):

        st.subheader("📚 Project Overview")

        st.write(
            "An AI-powered platform that helps students "
            "discover university events through natural "
            "language queries and semantic search."
        )

        st.markdown("**Discover campus activities**")

        st.caption("🎯 Technology Events  •  🤖 AI Workshops")
        st.caption("💼 Career Seminars  •  🎭 Cultural Festivals")
        st.caption("⚽ Sports Activities  •  ❤️ Health Programs")



# =====================================================
# 7. PROJECT OVERVIEW AND CHATBOT
# =====================================================

with st.container(border=True):

        st.subheader("💬 Campus AI Assistant")

        st.caption(
            "Ask questions about workshops, events and seminars."
        )

        if "messages" not in st.session_state:
            st.session_state.messages = []

        for message in st.session_state.messages[-4:]:

            with st.chat_message(message["role"]):
                st.write(message["content"])

        query = st.chat_input(
            "Ask about campus events..."
        )

        if query:

            st.session_state.messages.append({
                "role": "user",
                "content": query
            })

            q = query.lower()

            if "ai" in q or "artificial intelligence" in q:

                response = (
                    "AI Events:\n"
                    "- AI Seminar\n"
                    "- Generative AI Talk\n"
                    "- ML Research Symposium"
                )

            elif "career" in q:

                response = (
                    "Career Events:\n"
                    "- Career Guidance Seminar\n"
                    "- Resume Building Workshop\n"
                    "- Coding Interview Preparation"
                )

            elif "technology" in q or "tech" in q:

                response = (
                    "Technology Events:\n"
                    "- Technology Innovation Summit\n"
                    "- Cloud Computing Workshop"
                )

            elif "music" in q or "cultural" in q:

                response = (
                    "Cultural Activities:\n"
                    "- Music Festival\n"
                    "- Cultural Celebration"
                )

            elif "sport" in q:

                response = (
                    "Sports Activities:\n"
                    "- Annual Sports Meet\n"
                    "- Fitness and Wellness Program"
                )

            else:

                response = (
                    "I can help you discover AI workshops, "
                    "technology events, career seminars, "
                    "cultural activities and sports programs. "
                    "Connect your FAISS backend for live event retrieval."
                )

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

            st.rerun()

        if st.session_state.messages:

            if st.button("Clear Chat"):
                st.session_state.messages = []
                st.rerun()

with st.container(border=True):

        st.subheader("💡 Sample Queries")

        st.caption("• Any AI workshops? • Technology events this   week • Career guidance seminars • Recommend events")
# =====================================================
# 8. FOOTER
# =====================================================

st.divider()

st.caption(
    "🎓 BITS Pilani WILP  |  Developed by Amit Kumar  |  "
    "Student ID: 2025AA05996  |  "
    "Streamlit • FAISS • MiniLM • SQLite  |  © 2026"
)

