from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
# from langchain.chat_models import ChatOpenAI
from langchain_openai import ChatOpenAI
from langserve import add_routes
import uvicorn
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")


app = FastAPI(
    title="LangChain Server",
    version = "1.0",
    description="A simple API server for LangChain"
)

add_routes(app,
           ChatOpenAI(model="gpt-3.5-turbo"),
           path="/openai"
           )

model=ChatOpenAI(model="gpt-3.5-turbo")

llm=Ollama(model="llama3")

prompt1=ChatPromptTemplate.from_template("write an essay about {topic} with 100 words")
prompt2=ChatPromptTemplate.from_template("write a poem about {topic} with 100 words")


add_routes(app,
           prompt1 | model,
           path="/essay"


           )

add_routes(app,
           prompt2 | llm,
           path="/poem"

           
           )

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)