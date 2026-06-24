import os
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

load_dotenv()
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

# Initialize Hugging Face LLM model using API
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
    task="conversational"
)

chat_model = ChatHuggingFace(llm=llm)

Question = input("Enter your Question here..!!")
messages = [
    HumanMessage(content=Question)
]

response = chat_model.invoke(messages)
print(response)

