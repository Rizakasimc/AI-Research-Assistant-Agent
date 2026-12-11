
from langchain_ollama import ChatOllama
from tools.pdf_reader import read_research_pdf

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def compare_papers(pdf1, pdf2):

    paper1 = read_research_pdf(pdf1)
    paper2 = read_research_pdf(pdf2)

    prompt = f"""
    You are an academic research comparison assistant.

    Compare these two research papers using the following points:

    1. Research problem
    2. Objectives
    3. Methodology
    4. Dataset
    5. Algorithms used
    6. Results
    7. Limitations
    8. Advantages and disadvantages

    Finally, explain which paper has a stronger approach
    and why, based only on the available information.

    PAPER 1:
    {paper1[:5000]}

    PAPER 2:
    {paper2[:5000]}
    """

    response = llm.invoke(prompt)

    return response.content
