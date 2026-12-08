
import re
import streamlit as st
from memory import PreferenceMemory
from retrieval import EventRetriever


# --------------------------------------------------
# PAGE CONFIGURATION  
# --------------------------------------------------

st.set_page_config(
    page_title="BITS Pilani WILP | Campus AI Assistant",
    page_icon="🎓",
    layout="wide"
)


# --------------------------------------------------
# CUSTOM STYLING   
# --------------------------------------------------

st.markdown("""
<style>
.stApp {
    background: #f3f6fb;
    color: #263445;
    font-family: "Segoe UI", Arial, sans-serif;
}
[data-testid="stMainBlockContainer"] {
    max-width: 1500px;
    padding-top: 1rem;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #002b55, #075b91);
}
[data-testid="stSidebar"] * {
    color: white;
}
h1, h2, h3 {
    color: #003b70;
}
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e1e8f0;
    border-bottom: 3px solid #0876c9;
    border-radius: 8px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# EVENT CATEGORY DEFINITIONS  
# --------------------------------------------------

CATEGORY_TERMS = {
    "technology": [
        "technology", "tech", "ai", "artificial intelligence",
        "machine learning", "cloud", "coding", "robot",
        "data", "cybersecurity", "hackathon"
    ],
    "career": [
        "career", "job", "resume", "interview",
        "internship", "alumni", "leadership",
        "portfolio", "startup"
    ],
    "sports": [
        "sport", "football", "badminton", "fitness",
        "chess", "volleyball", "yoga", "table tennis"
    ],
    "cultural": [
        "cultural", "music", "dance", "photography",
        "theatre", "film", "art", "writing", "festival"
    ]
}


# --------------------------------------------------
# CATEGORY DETECTION  
# --------------------------------------------------

def detect_category(text):
    text = text.lower()

    for category, terms in CATEGORY_TERMS.items():
        for term in terms:
            if re.search(
                r"\b" + re.escape(term) + r"\b",
                text
            ):
                return category

    return None


# --------------------------------------------------
# VAGUE QUERY DETECTION
# --------------------------------------------------

def is_vague_query(query):
    normalized = re.sub(
        r"[^a-z\s]",
        "",
        query.lower()
    ).strip()

    vague_phrases = [
        "tell me about something",
        "tell me something",
        "something",
        "show me something",
        "what is happening",
        "anything",
        "surprise me",
        "show me events",
        "what can i do",
        "tell me about events"
    ]

    return normalized in vague_phrases


# --------------------------------------------------
# RECOMMENDATION QUERY DETECTION
# --------------------------------------------------

def is_recommendation_request(query):
    normalized = query.lower()

    phrases = [
        "recommend",
        "for me",
        "my interests",
        "something else",
        "another one"
    ]

    return any(
        phrase in normalized
        for phrase in phrases
    )


# --------------------------------------------------
# LOAD RETRIEVAL ENGINE
# --------------------------------------------------

@st.cache_resource(
    show_spinner="Loading MiniLM model and building FAISS event index..."
)
def load_retriever():
    return EventRetriever()


# --------------------------------------------------
# LOAD SQLITE MEMORY
# --------------------------------------------------

@st.cache_resource
def load_memory():
    return PreferenceMemory()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.image(
        "https://upload.wikimedia.org/wikipedia/en/d/d3/BITS_Pilani-Logo.svg",
        width=100
    )

    st.subheader("BITS PILANI WILP")
    st.caption("Campus Event Discovery Assistant")

    st.divider()

    user_key = st.text_input(
        "Demo user ID",
        value="student-demo-01",
        help="Use a non-sensitive demo ID."
    )

    st.caption(
        "Technology: Streamlit · MiniLM · FAISS · SQLite"
    )

    st.divider()

    st.markdown("**Project**")
    st.write("P24 — Campus Event Discovery Chatbot")

    st.caption(
        "Phase I capabilities: L5 Memory and L6 Semantic Retrieval"
    )

    if st.button("Clear saved demo memory"):

        load_memory().clear_user(user_key)

        st.session_state.messages = []

        st.success(
            "Saved preferences and demo turns cleared."
        )


# --------------------------------------------------
# APPLICATION HEADER
# --------------------------------------------------

st.title("🎓 BITS Pilani WILP")

st.caption(
    "Campus Event Discovery Chatbot | "
    "MiniLM semantic search with persistent SQLite preferences"
)


# --------------------------------------------------
# INITIALIZE BACKEND
# --------------------------------------------------

try:

    retriever = load_retriever()
    memory = load_memory()

except Exception as exc:

    st.error(
        "The retrieval backend could not start. "
        "Install requirements and check model download/network access."
    )

    st.exception(exc)
    st.stop()


# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

categories = retriever.categories()

preferences = memory.get_categories(user_key)

m1, m2, m3, m4 = st.columns(4)

m1.metric(
    "Indexed events",
    len(retriever.events)
)

m2.metric(
    "Embedding model",
    "MiniLM-L6-v2"
)

m3.metric(
    "Search index",
    "FAISS"
)

m4.metric(
    "Saved preferences",
    len(preferences)
)


# --------------------------------------------------
# SYSTEM INFORMATION
# --------------------------------------------------

left, right = st.columns([1.15, 1])

with left:

    with st.container(border=True):

        st.subheader("🧠 How the assistant works")

        st.write(
            "Your query is embedded with MiniLM. "
            "FAISS ranks event descriptions by vector similarity. "
            "The assistant uses SQLite to retain event-category "
            "preferences across turns and app restarts."
        )

        st.caption(
            "L5: SQLite preference memory | "
            "L6: MiniLM embeddings + FAISS vector retrieval"
        )


with right:

    with st.container(border=True):

        st.subheader("⭐ Remembered interests")

        if preferences:

            st.write(", ".join(preferences))

        else:

            st.write(
                "No saved interests yet. Tell the assistant "
                "what kinds of events you like."
            )

        st.caption(
            "Preferences are scoped to the demo user ID "
            "entered in the sidebar."
        )


# --------------------------------------------------
# CHATBOT INTERFACE
# --------------------------------------------------

st.subheader("💬 Campus AI Assistant")

st.caption(
    "Try: 'I am interested in technology events.' "
    "Then ask 'Recommend something for me.'"
)


# --------------------------------------------------
# CHAT HISTORY
# --------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = memory.recent_turns(
        user_key
    )


for msg in st.session_state.messages[-12:]:

    with st.chat_message(msg["role"]):

        st.markdown(msg["content"])


# --------------------------------------------------
# PROCESS USER QUERY
# --------------------------------------------------

query = st.chat_input(
    "Ask about campus events, or tell me what you are interested in..."
)


if query:

    # Save user query
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    memory.save_turn(
        user_key,
        "user",
        query
    )

    # Detect vague and recommendation queries
    vague_query = is_vague_query(query)

    recommendation_request = is_recommendation_request(
        query
    )

    # Update category memory only for meaningful, non-vague queries
    detected = detect_category(query)

    if detected and not vague_query:

        memory.remember_category(
            user_key,
            detected
        )

    current_preferences = memory.get_categories(
        user_key
    )

    # --------------------------------------------------
    # VAGUE QUERY HANDLING
    # --------------------------------------------------

    if vague_query:

        results = []

        response = (
            "I'd be happy to help you discover campus events! "
            "Could you clarify what type of event interests you? "
            "For example, technology workshops, sports activities, "
            "cultural events, or career development sessions."
        )

    else:

        # --------------------------------------------------
        # SEMANTIC RETRIEVAL
        # --------------------------------------------------

        retrieval_query = query

        if recommendation_request and current_preferences:

            retrieval_query += (
                " "
                + " ".join(current_preferences)
                + " events"
            )

        results = retriever.search(
            retrieval_query,
            k=5
        )

        # --------------------------------------------------
        # MEMORY-BASED RECOMMENDATION FALLBACK
        # --------------------------------------------------

        if (
            not results
            and recommendation_request
            and current_preferences
        ):

            results = retriever.search(
                "campus events "
                + " ".join(current_preferences),
                k=5
            )

        # --------------------------------------------------
        # GENERATE RESPONSE
        # --------------------------------------------------

        if results:

            lines = [
                "Here are the most relevant events "
                "I found using semantic retrieval:"
            ]

            for event in results[:5]:

                lines.append(
                    f"- **{event['title']}** "
                    f"({event['category'].title()}) — "
                    f"{event['description']} "
                    f"\n  Date: {event['event_date']} "
                    f"| Venue: {event['venue']} "
                    f"| Source: `{event['event_id']}` "
                    f"| Similarity: {event['similarity']:.3f}"
                )

            response = "\n".join(lines)

        else:

            response = (
                "I could not find a close match in the event catalogue. "
                "Try a category or describe the activity you want."
            )

    # --------------------------------------------------
    # SHOW REMEMBERED PREFERENCES
    # --------------------------------------------------

    if current_preferences:

        response += (
            "\n\n**Remembered interests:** "
            + ", ".join(current_preferences)
        )

    response += (
        "\n\n*You can ask a follow-up; your saved category "
        "preferences are retained in SQLite.*"
    )

    # --------------------------------------------------
    # SAVE ASSISTANT RESPONSE
    # --------------------------------------------------

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    memory.save_turn(
        user_key,
        "assistant",
        response
    )

    st.rerun()


# --------------------------------------------------
# EVENT CATALOGUE
# --------------------------------------------------

with st.expander("📅 Browse the event catalogue"):

    selected = st.selectbox(
        "Filter by category",
        ["all"] + categories
    )

    rows = (
        retriever.events
        if selected == "all"
        else [
            event
            for event in retriever.events
            if event["category"] == selected
        ]
    )

    st.dataframe(
        rows,
        use_container_width=True,
        hide_index=True
    )


# --------------------------------------------------
# DEMONSTRATION SCENARIOS
# --------------------------------------------------

with st.expander("🧪 Demonstration scenarios"):

    st.markdown("""
    1. **Technology discovery:** "Find AI and cloud workshops."

    2. **Career discovery:** "Show me resume and interview events."

    3. **Sports discovery:** "What sports activities are available?"

    4. **Cultural discovery:** "Find music and art events."

    5. **Multi-turn memory:** "I like technology events." →
       "Recommend something for me."

    6. **Vague query:** "Tell me about something."

    7. **Out-of-catalogue test:** "Find a deep-sea submarine event."
    """)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "BITS Pilani WILP | P24 Campus Event Discovery Chatbot | "
    "Synthetic demonstration dataset — replace with authorized "
    "campus event data before final submission."
)

