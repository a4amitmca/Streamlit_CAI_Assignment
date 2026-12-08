# P24 — Campus Event Discovery Chatbot (Phase I)

## Implemented capabilities
- **L1–L3 conversation workflow:** Streamlit chat UI, input handling, response construction, session-level dialogue display and error handling.
- **L5 memory:** SQLite stores user-scoped event-category preferences and recent conversation turns. Preferences persist across app restarts.
- **L6 semantic retrieval:** `sentence-transformers/all-MiniLM-L6-v2` creates normalized sentence embeddings ; FAISS `IndexFlatIP` ranks the event descriptions by cosine similarity (inner product on normalized vectors).

## Project structure
- `app.py` — Streamlit interface and conversation orchestration
- `retrieval.py` — MiniLM embedding generation and FAISS retrieval
- `memory.py` — SQLite preference and turn persistence
- `data/events.csv` — 40 synthetic sample campus events
- `tests/test_memory.py` — SQLite persistence and isolation tests

## Run locally python code
Python 3.10 or 3.11 is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

The first run downloads the MiniLM model and can take time. Internet access may be needed for the first model download. Keep the generated SQLite database local; it is excluded from source control in a real repository.

## Demonstrate the two capabilities
1. In the sidebar, keep `student-demo-01` as the demo user ID.
2. Ask: `I am interested in technology events`.
3. Ask: `Recommend something for me`.
4. Restart Streamlit and ask: `What events match my interests?`.
5. Show the remembered interest and retrieved event IDs/similarity scores.
6. Change the demo user ID to `student-demo-02` to show user isolation.

## Suggested five positive scenarios
1. Technology / AI event search.
2. Career / resume event search.
3. Sports event search.
4. Cultural / music event search.
5. Multi-turn recommendation using a remembered category preference.

## Suggested negative / edge scenarios
- Out-of-catalogue request: `Find a deep-sea submarine event`.
- Unknown or vague request: `Tell me about something`.
- Empty input: Streamlit chat input does not submit empty messages.

Run the included memory tests:
```bash
python -m unittest discover -s tests -v
```

## Important evidence and submission notes
The included dataset is synthetic demonstration data. Replace it with your authorized project dataset if your group has one. The test file contains automated unit tests, not screenshots of seven executed end-to-end chatbot conversations. Execute and record all seven assignment tests yourself, including actual output, pass/fail and screenshots/logs.

The report must separately include the two architecture diagrams, five-row use-case table, technology justification, limitations, four-member contribution matrix, Git commit evidence, GitHub URL, Microsoft Stream URL and AI-use disclosure. Do not invent team contributions, commits, test outcomes or video timestamps.

## Limitations
- Retrieval is semantic similarity over a static CSV catalogue; it does not verify live event availability.
- Category preference extraction is a transparent keyword-based rule, while event matching itself uses MiniLM + FAISS.
- The sample data is synthetic and dates/venues are demonstration values.
- No external LLM is used; responses are assembled from retrieved event records.
