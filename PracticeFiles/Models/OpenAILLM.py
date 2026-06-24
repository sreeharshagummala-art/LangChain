import os
from dotenv import load_dotenv
from langchain_classic.chains import llm
from langchain_openai import ChatOpenAI

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_KEY)

Question = input("Enter your Question here..!!")
response = llm.invoke(Question)
print(response.content)
