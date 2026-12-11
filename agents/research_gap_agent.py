
from langchain_ollama import ChatOllama
from tools.pdf_reader import read_research_pdf

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

def analyze_research_gaps(file_path):

    paper_text = read_research_pdf(file_path)

    prompt = f"""
    You are an academic research gap analysis assistant.

    Analyze the following research paper.

    Identify:

    1. Existing research problem
    2. Limitations of the study
    3. Limitations of the dataset
    4. Limitations of the methodology
    5. Unexplored research areas
    6. Possible research gaps
    7. Suggested future research directions
    8. Possible MSc project topics based on these gaps

    Important:
    - Use evidence from the provided paper.
    - Do not invent missing information.
    - Clearly distinguish stated limitations from
      your own suggested research opportunities.
    - Explain in simple academic language.

    RESEARCH PAPER:
    {paper_text[:12000]}
    """

    response = llm.invoke(prompt)

    return response.content
