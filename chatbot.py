import json
import re
import sqlite3
from pathlib import Path

import streamlit as st


FAQ_PATH = Path("docs/helpdesk_faq.json")
REPORT_PATH = Path("reports/validation_report.txt")
DATABASE_PATH = Path("database/ena.db")


st.set_page_config(
    page_title="ENA Metadata Helpdesk Assistant",
    page_icon="🧬",
    layout="wide"
)

st.title("🧬 ENA Metadata Helpdesk Assistant")
st.caption(
    "Grounded support prototype using curated documentation, "
    "validation outputs and SQLite records."
)


@st.cache_data
def load_faq():
    with open(FAQ_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def normalise_words(text):
    return set(re.findall(r"[a-z0-9_]+", text.lower()))


def retrieve_answer(question, faq_entries):
    question_words = normalise_words(question)

    best_entry = None
    best_score = 0

    for entry in faq_entries:
        search_text = " ".join(
            entry["keywords"]
            + [entry["question"], entry["answer"]]
        )

        entry_words = normalise_words(search_text)
        score = len(question_words.intersection(entry_words))

        if score > best_score:
            best_score = score
            best_entry = entry

    if best_entry is None or best_score == 0:
        return (
            "I could not find a reliable answer in the curated support "
            "documentation. Please escalate this question to a human "
            "support specialist.",
            "Low"
        )

    confidence = "High" if best_score >= 3 else "Medium"

    return best_entry["answer"], confidence


def read_validation_report():
    if not REPORT_PATH.exists():
        return "No validation report is currently available."

    return REPORT_PATH.read_text(encoding="utf-8")


def get_database_summary():
    if not DATABASE_PATH.exists():
        return "The sample database does not exist yet."

    connection = sqlite3.connect(DATABASE_PATH)

    try:
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM samples")
        total_samples = cursor.fetchone()[0]

        cursor.execute("""
            SELECT sample_name, organism, sequencing_platform,
                   collection_date, country
            FROM samples
            ORDER BY id DESC
            LIMIT 1
        """)

        latest = cursor.fetchone()

    finally:
        connection.close()

    if latest is None:
        return "The database exists but contains no samples."

    return (
        f"The database contains {total_samples} sample(s). "
        f"The latest record is {latest[0]}, organism {latest[1]}, "
        f"sequenced using {latest[2]}, collected on {latest[3]} "
        f"in {latest[4]}."
    )


def answer_question(question, faq_entries):
    lower_question = question.lower()

    if any(
        phrase in lower_question
        for phrase in [
            "validation report",
            "my report",
            "overall status",
            "is my metadata valid"
        ]
    ):
        return read_validation_report(), "Direct system result"

    if any(
        phrase in lower_question
        for phrase in [
            "how many samples",
            "database summary",
            "latest sample",
            "database record"
        ]
    ):
        return get_database_summary(), "Direct database result"

    return retrieve_answer(question, faq_entries)


faq_entries = load_faq()

with st.sidebar:
    st.header("About this prototype")

    st.write(
        "This assistant answers from a curated FAQ, the latest validation "
        "report and the SQLite sample database."
    )

    st.warning(
        "It does not replace official ENA documentation or human support."
    )

    st.subheader("Example questions")

    st.code(
        "Which fields are required?\n"
        "What date format should I use?\n"
        "Which platforms are accepted?\n"
        "Is my metadata valid?\n"
        "How many samples are in the database?"
    )


if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello. Ask me about metadata validation, JSON Schema, "
                "XML/XSD, accepted fields or the current validation result."
            )
        }
    ]


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        if message.get("confidence"):
            st.caption(f"Answer confidence: {message['confidence']}")


question = st.chat_input("Ask an ENA metadata support question")


if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.write(question)

    answer, confidence = answer_question(question, faq_entries)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer,
            "confidence": confidence
        }
    )

    with st.chat_message("assistant"):
        st.write(answer)
        st.caption(f"Answer confidence: {confidence}")
