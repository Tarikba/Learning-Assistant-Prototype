
# Learning Assistant Prototype

This is a prototype of an AI-based Learning Assistant developed for Semester Project lecture. It is a locally hosted, desktop application that utilizes Retrieval-Augmented Generation (RAG) to answer questions strictly based on provided educational materials.

## Technologies Used
* **Frontend:** Python with `customtkinter` for a threaded, responsive native GUI.
* **Backend:** `langchain` and `chromadb` for document chunking, vector embeddings, and retrieval.
* **LLM Integration:** OpenAI API (model: `gpt-3.5-turbo`).

## Project Structure
* `doc/` - Contains the latest Semester Project Report (PDF).
* `src/` - Contains the application source code (`app.py`, `llm_api.py`), the `data/` folder for the local knowledge base, and the `.env` file configuration.
* `bin/` - Contains execution instructions for the reviewer.

## How to Run Locally
1. Ensure you have an Anaconda Python (3.9 or higher) environment installed.
2. Open a terminal and install the required dependencies:
   ```bash
   pip install openai customtkinter python-dotenv langchain-openai langchain-community tiktoken chromadb
3. Navigate to the `src/` folder and open the `.env` file. Paste your own OpenAI API Key inside it.
4. Run the application with the command below:
    ```bash
   python app.py
