from langchain_community.chat_models import ChatOllama

llm = ChatOllama(model="gemma:2b")

Question = input("Enter your Question here..!!")
response = llm.invoke(Question)
print(response.content)