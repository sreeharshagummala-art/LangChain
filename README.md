# LangChain Project

This project is a Python-based application built using LangChain and LangGraph for experimenting with AI agents, workflows, and LLM-powered automation.

******************************************************************************************************************************************************************************************************************************************************************************

## Prerequisites

- Python 3.12+ (recommended)
- IntelliJ IDEA / PyCharm
- OpenAI API Key
- Ollama download (To access open source LLM's)
- Streamlit (Open source Python framework which can be used to build Web App's or UI for our python project)

******************************************************************************************************************************************************************************************************************************************************************************

## Setup

### 1. Create and Activate Virtual Environment (This will be automatically done when you select Python while creating a Project. Skip this if you have done the same.)

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Mac/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install langchain
pip install langchain-openai
pip install langchain-community #This has classes that allow us to access open source models
pip install langgraph
pip install python-dotenv #This is for loading environment variables from .env file. We can also set environment variables directly in the system without using this package.
pip install streamlit #This is for UI requirements
pip install langchain-huggingface #Can create free API key on HuggingFace and use it to access their models. This is an alternative to using Ollama for open source models.
```

Or:

```bash
pip install -r requirements.txt
```
******************************************************************************************************************************************************************************************************************************************************************************

## Project Structure

```text
LangChain Project/
│
├── .venv/
├── main.py
├── README.md
├── requirements.txt
└── .env
```

******************************************************************************************************************************************************************************************************************************************************************************

## Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key_here
```

******************************************************************************************************************************************************************************************************************************************************************************

## Sample LangChain Program

```python
from langchain_openai import ChatOpenAI

OPENAI_API_KEY="your_api_key_here" #(Skip this if you are getting API key from env variables)
llm = ChatOpenAI(
    model="gpt-4o-mini", api_key=OPENAI_API_KEY
)

Question = input("Enter your Question here..!!")
response = llm.invoke(Question)
print(response.content)
```

## To use open source LLM models
Download Ollama
open cmd > type ollama to see if its installed
cmd > ollama pull gemma:2b #This pulls gemma LLM model

```python
from langchain_community.chat_models import ChatOllama

llm = ChatOllama(model="gemma:2b")

Question = input("Enter your Question here..!!")
response = llm.invoke(Question)
print(response.content)
```

******************************************************************************************************************************************************************************************************************************************************************************

## Running the Project

```bash
python main.py
```

For Streamlit run: (runs on stramlit server/opens browser and displays the UI)
```bash
streamlit run main.py
```

******************************************************************************************************************************************************************************************************************************************************************************

## Debugging
use this import
from langchain_core.globals import set_debug