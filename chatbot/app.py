# from langchain_openai
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import strOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

#langsmith tracing
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("lANGCHAIN_API_KEY")

promt=ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that helps answer questions about the world."),
    ("user", "Question:{question}"),
 ]
)

##streamlit framework
st.title("Chatbot with Langchain and Streamlit")
input_question = st.text_input("Ask a question about the world:")

#openAI llm call    


llm=ChatOpenAI(model="gpt-3.5-turbo")
output_parser = strOutputParser()
chain=promt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))")