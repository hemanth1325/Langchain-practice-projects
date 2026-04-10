# from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# LangSmith tracing
os.environ["LANGCHAIN_TRACING_V2"] = "true"
# os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

# Prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that helps answer questions about the world."),
    ("user", "Question: {question}")
])

# Streamlit UI
st.title("Chatbot with LangChain and Streamlit")
input_question = st.text_input("Ask a question about the world:")

# LLM
llm = Ollama(model="llama3")

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if input_question:
    st.write(chain.invoke({"question": input_question}))