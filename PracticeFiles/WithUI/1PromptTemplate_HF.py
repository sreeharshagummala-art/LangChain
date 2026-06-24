import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.messages import HumanMessage
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint

st.title("Career Guide")

load_dotenv()
HUGGINGFACEHUB_API_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
    task="conversational"
)

prompt = PromptTemplate(
    input_variables = ["Education","Target Career","Experience"],
    template = """
                    You are a career guide. 
                    You will be given parameters like {Education}, {Target career}, {Experience} in target career (if any).
                    Provide answers on next things to do, what courses they should be targeting, any alternate career related to target.
                """
)
chat_model = ChatHuggingFace(llm=llm)

Education = st.text_input("Education(Present/Future)")
Target_Career = st.text_input("Target Career")
Experience = st.text_input("Experience")

# Create message with the 3 parameters
if Education and Target_Career and Experience:
    formatted_message = f"""
    Education: {Education}
    Target Career: {Target_Career}
    Experience: {Experience}
    """

    messages = [
        HumanMessage(content=formatted_message)
    ]

    response = chat_model.invoke(messages)
    st.write(response.content)
else:
    st.info("Please fill in all fields to get career guidance")
