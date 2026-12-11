
import arxiv
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.prebuilt import create_react_agent


# Create an academic paper search tool
@tool
def search_research_papers(query: str) -> str:
    """Search academic research papers on arXiv."""

    client = arxiv.Client()

    search = arxiv.Search(
        query=query,
        max_results=5,
        sort_by=arxiv.SortCriterion.Relevance
    )

    results = []

    for paper in client.results(search):
        results.append(
            f"""
            Title: {paper.title}
            Authors: {', '.join(str(a) for a in paper.authors)}
            Summary: {paper.summary}
            Link: {paper.entry_id}
            """
        )

    if not results:
        return "No research papers found."

    return "\n".join(results)


# Connect our local AI model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


# Create the research agent
research_agent = create_react_agent(
    model=llm,
    tools=[search_research_papers]
)


# Function to ask the agent

def run_research_agent(question):

    response = research_agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    for message in response["messages"]:

        print("\nMessage type:", type(message).__name__)

        if hasattr(message, "tool_calls"):
            if message.tool_calls:
                print("Tools called:", message.tool_calls)

    return response["messages"][-1].content

