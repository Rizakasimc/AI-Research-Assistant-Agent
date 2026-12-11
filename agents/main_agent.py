
from langchain_ollama import ChatOllama
from agents.research_agent import search_research_papers
from agents.paper_summarizer import summarize_paper
from agents.paper_comparator import compare_papers
from agents.research_gap_agent import analyze_research_gaps
from agents.dataset_finder import find_datasets


# =====================================
# LOCAL AI MODEL
# =====================================

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0,
    num_predict=250,
    num_ctx=4096,
    keep_alive="30m"
)


# =====================================
# MAIN RESEARCH ASSISTANT
# =====================================

def ask_research_assistant(question):

    q = question.lower().strip()

    # 1. RESEARCH PAPER SEARCH
    if any(word in q for word in [
        "find research papers",
        "search research papers",
        "search papers",
        "find papers",
        "research paper search"
    ]):
        return str(
            search_research_papers.invoke({"query": question})
        )

    # 2. PDF SUMMARIZATION
    elif any(word in q for word in [
        "summarize pdf",
        "summarise pdf",
        "summarize this paper",
        "summarise this paper"
    ]):
        return (
            "Please upload your PDF in the PDF Summarization section."
        )

    # 3. PAPER COMPARISON
    elif any(word in q for word in [
        "compare papers",
        "compare research papers",
        "compare two papers"
    ]):
        return (
            "Please upload both PDFs in the Paper Comparison section."
        )

    # 4. RESEARCH GAP ANALYSIS
    elif any(word in q for word in [
        "research gap",
        "research gaps",
        "identify gaps",
        "find gaps"
    ]):
        return (
            "Please upload your PDF in the Research Gap Analysis section."
        )

    # 5. DATASET SEARCH
    elif any(word in q for word in [
        "find datasets",
        "search datasets",
        "dataset for",
        "datasets for"
    ]):
        return str(find_datasets(question))

    # 6. GENERAL QUESTIONS
    else:
        response = llm.invoke(
            "Answer clearly and accurately in simple academic language. "
            "For simple questions, keep the answer concise.\n\n"
            + question
        )
        return response.content
