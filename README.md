# AI Research Assistant Agent

An AI-powered research assistant developed using Python and Generative AI to help students and researchers perform academic research tasks efficiently.

The system uses LangChain, LangGraph, Ollama, Llama 3.2 and Streamlit to provide an interactive research assistance platform.

## Features

- **Research Paper Search:** Search for academic research papers using arXiv.
- **PDF Summarization:** Summarize research papers from PDF documents.
- **Paper Comparison:** Compare two research papers and understand their differences.
- **Research Gap Analysis:** Identify research gaps, limitations and possible future research directions.
- **Dataset Finder:** Discover datasets related to specific research topics.
- **Interactive Interface:** User-friendly interface developed using Streamlit.
- **Local AI Model:** Uses Llama 3.2 through Ollama.

## Technologies Used

- Python
- Streamlit
- LangChain
- LangGraph
- Ollama
- Llama 3.2
- arXiv
- PyPDF

## Project Structure

```text
AI-Research-Assistant-Agent/
│
├── agents/
│   ├── main_agent.py
│   ├── research_agent.py
│   ├── paper_summarizer.py
│   ├── paper_comparator.py
│   ├── research_gap_agent.py
│   └── dataset_finder.py
│
├── tools/
│   └── pdf_reader.py
│
├── papers/
│
├── app.py
├── main.py
├── test_main_agent.py
├── requirements.txt


## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/AI-Research-Assistant-Agent.git
cd AI-Research-Assistant-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Ollama

Download Ollama from https://ollama.com/

Download the Llama 3.2 model:

```bash
ollama pull llama3.2:3b
```

### 6. Run the Application

```bash
streamlit run app.py
```

The application will open in your web browser.

## Future Enhancements

- Integration with additional academic research databases.
- Improved paper recommendation.
- Citation generation and reference management.
- Advanced research report generation.

## Author

**Riza Kasim C**

MSc Computer Science
