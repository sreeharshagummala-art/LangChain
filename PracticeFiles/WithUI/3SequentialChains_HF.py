import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

st.title("Career Guide")

load_dotenv()
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
    task="conversational"
)

education_prompt = PromptTemplate(
    input_variables = ["Education"],
    template = """
                    You are a career guide. 
                    You will be given parameters like {Education}.
                    Provide an apt title for the career guidance based on the education provided.
                """
)

careerGuide_prompt = PromptTemplate(
    input_variables = ["Title"],
    template = """
                    You are a career guide. 
                    Fetch the {Title} on the page.
                    Write steps to achieve the position
                """
)
chat_model = ChatHuggingFace(llm=llm)

Education = st.text_input("Education(Present/Future)")

chain1 = education_prompt | chat_model | StrOutputParser()
# Map the title output from chain1 to chain2's input
chain2 = careerGuide_prompt | chat_model | StrOutputParser()
finalChain = chain1 | RunnableLambda(lambda x: {"Title": x}) | chain2

if Education:
    response = finalChain.invoke({"Education": Education})
    st.write(response)

else:
    st.info("Please fill in all fields to get career guidance")
