
import streamlit as st
import tempfile
import os

from agents.main_agent import ask_research_assistant
from agents.research_agent import run_research_agent
from agents.paper_summarizer import summarize_paper
from agents.paper_comparator import compare_papers
from agents.research_gap_agent import analyze_research_gaps
from agents.dataset_finder import find_datasets


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# DARK THEME CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}

/* Main content */
.main .block-container {
    padding-top: 2rem;
    padding-bottom: 5rem;
}

/* General text */
.stApp p,
.stApp label,
.stApp li,
.stApp span {
    color: #e2e8f0;
}

/* Headings */
h1, h2, h3, h4 {
    color: #f8fafc !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #111827;
    border-right: 1px solid #334155;
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] li {
    color: #f1f5f9 !important;
}

/* Sidebar radio buttons */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #f1f5f9 !important;
}

/* Cards */
.feature-card {
    background-color: #172337;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 14px;
    margin-bottom: 15px;
}

.feature-card h4 {
    color: #93c5fd !important;
}

.feature-card p {
    color: #e2e8f0 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background-color: #172337;
    border: 1px solid #334155;
    border-radius: 14px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Text input */
.stTextInput input,
.stTextArea textarea {
    background-color: #172337 !important;
    color: #ffffff !important;
    border: 1px solid #475569 !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    background-color: #111827 !important;
    border: 1px solid #475569 !important;
    border-radius: 12px !important;
}

[data-testid="stChatInput"] textarea {
    background-color: #172337 !important;
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #cbd5e1 !important;
    -webkit-text-fill-color: #cbd5e1 !important;
}

/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background-color: #2563eb !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background-color: #1d4ed8 !important;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: #172337;
    border: 1px dashed #64748b;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stFileUploader"] section {
    background-color: #172337 !important;
}

/* Captions */
[data-testid="stCaptionContainer"] {
    color: #cbd5e1 !important;
}

/* Dividers */
hr {
    border-color: #334155 !important;
}

/* Success and error messages */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Links */
a {
    color: #60a5fa !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# HELPER: SAVE UPLOADED PDF TEMPORARILY
# --------------------------------------------------

def save_uploaded_pdf(uploaded_file):

    if uploaded_file is None:
        return None

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".pdf"
    ) as temp_file:

        temp_file.write(uploaded_file.getvalue())

        return temp_file.name


def run_pdf_task(uploaded_files, task_function):

    paths = []

    try:
        for uploaded_file in uploaded_files:
            path = save_uploaded_pdf(uploaded_file)
            paths.append(path)

        return task_function(*paths)

    finally:
        for path in paths:
            if path and os.path.exists(path):
                os.remove(path)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 📚 Research AI")

    st.caption("Your intelligent research companion")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Choose a feature",
        [
            "🏠 Home",
            "💬 AI Chat",
            "🔍 Research Paper Search",
            "📄 PDF Summarization",
            "⚖️ Paper Comparison",
            "💡 Research Gap Analysis",
            "📊 Dataset Finder"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Technology")

    st.markdown("""
    - 🧠 Llama 3.2
    - ⚙️ LangGraph
    - 🐍 Python
    - 🌐 Streamlit
    """)

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("AI Research Assistant | MSc Project")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    "<h1>📚 AI Research Assistant</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='color:#94a3b8;'>"
    "Discover research. Analyze papers. Generate insights."
    "</p>",
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "🏠 Home":

    st.markdown("## Welcome to your Research Assistant")

    st.write(
        "Choose a research task from the sidebar to get started."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="feature-card">
            <h4>🔍 Research Discovery</h4>
            <p>Search academic research papers by topic.</p>
        </div>

        <div class="feature-card">
            <h4>📄 PDF Summarization</h4>
            <p>Upload and understand research papers.</p>
        </div>

        <div class="feature-card">
            <h4>💡 Research Gap Analysis</h4>
            <p>Explore limitations and possible research directions.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="feature-card">
            <h4>⚖️ Paper Comparison</h4>
            <p>Compare research methods and results.</p>
        </div>

        <div class="feature-card">
            <h4>📊 Dataset Discovery</h4>
            <p>Find datasets related to your research topic.</p>
        </div>

        <div class="feature-card">
            <h4>💬 AI Chat</h4>
            <p>Ask questions using natural language.</p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# AI CHAT
# --------------------------------------------------

elif page == "💬 AI Chat":

    st.markdown("## 💬 Chat with Research AI")

    st.caption(
        "Ask questions or request research assistance."
    )

    for message in st.session_state.messages:

        with st.chat_message(
            message["role"],
            avatar="🧑‍🎓" if message["role"] == "user" else "🤖"
        ):

            st.markdown(message["content"])

    question = st.chat_input(
        "Ask anything about your research..."
    )

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user", avatar="🧑‍🎓"):
            st.markdown(question)

        with st.chat_message("assistant", avatar="🤖"):

            with st.spinner("Research AI is thinking..."):

                try:

                    answer = ask_research_assistant(question)

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    st.error(f"Error: {e}")


# --------------------------------------------------
# RESEARCH PAPER SEARCH
# --------------------------------------------------

elif page == "🔍 Research Paper Search":

    st.markdown("## 🔍 Research Paper Search")

    st.write("Search for academic papers using a research topic.")

    topic = st.text_input(
        "Enter research topic",
        placeholder="Example: Fake News Detection using Deep Learning"
    )

    if st.button("🔎 Search Research Papers"):

        if topic.strip():

            with st.spinner("Searching academic papers..."):

                try:

                    result = run_research_agent(topic)

                    st.markdown("### Search Results")
                    st.markdown(result)

                except Exception as e:

                    st.error(f"Search failed: {e}")

        else:

            st.warning("Please enter a research topic.")


# --------------------------------------------------
# PDF SUMMARIZATION
# --------------------------------------------------

elif page == "📄 PDF Summarization":

    st.markdown("## 📄 Research Paper Summarization")

    st.write("Upload a research paper to generate its summary.")

    uploaded_pdf = st.file_uploader(
        "Upload research paper",
        type=["pdf"],
        key="summary_pdf"
    )

    if st.button("Generate Summary"):

        if uploaded_pdf:

            with st.spinner("Reading and summarizing PDF..."):

                try:

                    result = run_pdf_task(
                        [uploaded_pdf],
                        summarize_paper
                    )

                    st.markdown("### Research Paper Summary")
                    st.markdown(result)

                except Exception as e:

                    st.error(f"Summarization failed: {e}")

        else:

            st.warning("Please upload a PDF file.")


# --------------------------------------------------
# PAPER COMPARISON
# --------------------------------------------------

elif page == "⚖️ Paper Comparison":

    st.markdown("## ⚖️ Research Paper Comparison")

    st.write("Upload two research papers to compare them.")

    pdf1 = st.file_uploader(
        "Upload first research paper",
        type=["pdf"],
        key="compare_pdf1"
    )

    pdf2 = st.file_uploader(
        "Upload second research paper",
        type=["pdf"],
        key="compare_pdf2"
    )

    if st.button("Compare Research Papers"):

        if pdf1 and pdf2:

            with st.spinner("Comparing research papers..."):

                try:

                    result = run_pdf_task(
                        [pdf1, pdf2],
                        compare_papers
                    )

                    st.markdown("### Paper Comparison Results")
                    st.markdown(result)

                except Exception as e:

                    st.error(f"Comparison failed: {e}")

        else:

            st.warning("Please upload both PDF files.")


# --------------------------------------------------
# RESEARCH GAP ANALYSIS
# --------------------------------------------------

elif page == "💡 Research Gap Analysis":

    st.markdown("## 💡 Research Gap Analysis")

    st.write(
        "Upload a research paper to identify limitations and "
        "possible research gaps."
    )

    gap_pdf = st.file_uploader(
        "Upload research paper",
        type=["pdf"],
        key="gap_pdf"
    )

    if st.button("Analyze Research Gaps"):

        if gap_pdf:

            with st.spinner("Analyzing research gaps..."):

                try:

                    result = run_pdf_task(
                        [gap_pdf],
                        analyze_research_gaps
                    )

                    st.markdown("### Research Gap Analysis")
                    st.markdown(result)

                except Exception as e:

                    st.error(f"Gap analysis failed: {e}")

        else:

            st.warning("Please upload a PDF file.")


# --------------------------------------------------
# DATASET FINDER
# --------------------------------------------------

elif page == "📊 Dataset Finder":

    st.markdown("## 📊 Research Dataset Finder")

    st.write(
        "Find publicly available datasets related to your topic."
    )

    topic = st.text_input(
        "Enter dataset topic",
        placeholder="Example: Fake News Detection"
    )

    if st.button("Find Datasets"):

        if topic.strip():

            with st.spinner("Searching datasets..."):

                try:

                    result = find_datasets(topic)

                    st.markdown("### Dataset Search Results")
                    st.markdown(result)

                except Exception as e:

                    st.error(f"Dataset search failed: {e}")

        else:

            st.warning("Please enter a topic.")
