# News Agent: AI-Powered Research & Blogging Crew

This project leverages **CrewAI** and **Google Gemini** to create an autonomous team of AI agents that research the latest news on a specific topic and generate a professional, high-quality blog post.

## 🚀 Overview

The system consists of two specialized agents:
1.  **Senior Researcher**: Scours the internet and various sources (books, blogs) for the latest updates and historical context on a given topic.
2.  **Blog Writer**: Takes the researcher's findings and transforms them into an engaging, well-structured, and informative blog post.

## 🛠️ Tech Stack

-   **Framework**: [CrewAI](https://github.com/joaomdmoura/crewai)
-   **LLM**: [Google Gemini 1.5 Flash](https://aistudio.google.com/) (via `langchain-google-genai`)
-   **Search Tool**: [Serper.dev](https://serper.dev/) (via `SerperDevTool`)
-   **Environment Management**: `python-dotenv`

## 📋 Prerequisites

-   **Python 3.10 - 3.13** (Note: Python 3.14 may have dependency compatibility issues)
-   **Google API Key**: Get one from [Google AI Studio](https://aistudio.google.com/app/apikey)
-   **Serper API Key**: Get one from [Serper.dev](https://serper.dev/)

## ⚙️ Installation & Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd news-agent
    ```

2.  **Create a Virtual Environment**:
    ```bash
    python -m venv .venv
    # Activate on Windows:
    .\.venv\Scripts\Activate.ps1
    # Activate on Mac/Linux:
    source .venv/bin/activate
    ```

3.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configure Environment Variables**:
    Create a `.env` file in the root directory and add your API keys:
    ```env
    GOOGLE_API_KEY=your_gemini_api_key_here
    SERPER_API_KEY=your_serper_api_key_here
    ```

## 🏃 Running the Project

You can run the project using the helper script `run.py` or by executing the crew script directly:

**Using the helper script:**
```bash
python run.py
```

**Direct Execution:**
```bash
python crew/crew.py
```

## 📂 Project Structure

-   `crew/`
    -   `agents.py`: Defines the AI agents and their configurations.
    -   `tasks.py`: Defines the specific tasks for each agent.
    -   `tools.py`: Initialises the search tools.
    -   `crew.py`: Assembles the crew and kicks off the process.
-   `run.py`: A root-level helper script for environment checks and execution.
-   `requirements.txt`: List of Python dependencies.

## 📄 License

[MIT License](LICENSE)
