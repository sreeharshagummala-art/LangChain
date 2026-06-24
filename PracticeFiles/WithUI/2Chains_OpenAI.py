import os
import streamlit as st
from dotenv import load_dotenv
from langchain_classic.chains.api.openapi import chain
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

st.title("Career Guide")

load_dotenv()
OPENAI_API_TOKEN = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_TOKEN)

prompt = PromptTemplate(
    input_variables = ["Education","Target Career","Experience"],
    template = """
                    You are a career guide. 
                    You will be given parameters like {Education}, {Target career}, {Experience} in target career (if any).
                    Provide answers on next things to do, what courses they should be targeting, any alternate career related to target.
                """
)

Education = st.text_input("Education(Present/Future)")
Target_Career = st.text_input("Target Career")
Experience = st.text_input("Experience")

chain = prompt | llm

if Education and Target_Career and Experience:
    response = chain.invoke({"Education":Education,
                             "Target_career":Target_Career,
                             "Experience":Experience
    })
    st.write(response.content)

else:
    st.info("Please fill in all fields to get career guidance")
