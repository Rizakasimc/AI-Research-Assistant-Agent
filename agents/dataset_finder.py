
from huggingface_hub import HfApi
from langchain_ollama import ChatOllama

api = HfApi()

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)


def find_datasets(topic):

    datasets = api.list_datasets(
        search=topic,
        sort="downloads",
        limit=5
    )

    results = []

    for dataset in datasets:

        results.append(
            f"""
            Dataset ID: {dataset.id}
            Downloads: {dataset.downloads}
            Likes: {dataset.likes}
            """
        )

    if not results:
        return "No matching datasets found."

    dataset_info = "\n".join(results)

    prompt = f"""
    You are a dataset research assistant.

    Explain the following dataset search results
    for the topic: {topic}

    For each dataset:
    1. Show its name.
    2. Show its downloads and likes.
    3. Provide its Hugging Face URL using its Dataset ID.
    4. Explain that the user should check its contents,
       features and license before using it.

    Do not invent dataset details.

    Search results:
    {dataset_info}
    """

    response = llm.invoke(prompt)

    return response.content
