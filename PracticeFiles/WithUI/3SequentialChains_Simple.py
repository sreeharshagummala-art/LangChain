import os
import streamlit as st
from dotenv import load_dotenv
from langchain_classic.chains.api.openapi import chain
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI

st.title("Career Guide")

load_dotenv()
OPENAI_API_TOKEN = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(model="gpt-4o-mini", api_key=OPENAI_API_TOKEN)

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

Education = st.text_input("Education(Present/Future)")

chain1 = education_prompt | llm | StrOutputParser
chain2 = careerGuide_prompt | llm
finalChain = chain1 | chain2

if Education:
    response = finalChain.invoke({"Education":Education})
    st.write(response.content)

else:
    st.info("Please fill in all fields to get career guidance")
