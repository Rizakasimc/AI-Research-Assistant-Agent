
from langchain_ollama import ChatOllama
from tools.pdf_reader import read_research_pdf

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def summarize_paper(file_path):

    paper_text = read_research_pdf(file_path)

    prompt = f"""
    You are an academic research assistant.

    Analyze this research paper and explain:

    1. Research problem
    2. Objectives
    3. Methodology
    4. Dataset used
    5. Algorithms used
    6. Results
    7. Limitations
    8. Future scope

    Use simple academic language.

    Research paper:
    {paper_text[:12000]}
    """

    response = llm.invoke(prompt)

    return response.content
