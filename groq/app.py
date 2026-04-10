import streamlit as st
import time
from langchain_community.document_loaders import WebBaseLoader
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import FAISS

# ---------------------------
# Create vector store once
# ---------------------------
if "vectors" not in st.session_state:

    # Initialize embeddings
    st.session_state.embeddings = OllamaEmbeddings(model="llama2")  # you can also use "llama2-chat" if installed locally

    # Load documents from URL
    loader = WebBaseLoader("https://docs.langchain.com/langsmith/home")
    docs = loader.load()

    # Split documents into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    final_documents = text_splitter.split_documents(docs)

    # Create FAISS vector store
    vectors = FAISS.from_documents(final_documents, st.session_state.embeddings)
    st.session_state.vectors = vectors

# ---------------------------
# Streamlit UI
# ---------------------------
st.title("Chat with LangChain + Ollama (Local)")

# Initialize Ollama LLM (local, no API key needed)
llm = OllamaLLM(model="llama2")  # you can also use "llama2-chat" if installed locally

# Prompt template
prompt = ChatPromptTemplate.from_template(
    """
Answer the question based on the following context:
{context}

Question: {input}
"""
)

# Create document chain
document_chain = create_stuff_documents_chain(llm, prompt)

# Create retrieval chain
retriever = st.session_state.vectors.as_retriever()
retrieval_chain = create_retrieval_chain(retriever, document_chain)

# ---------------------------
# User input
# ---------------------------
user_prompt = st.text_input("Enter your question")

if user_prompt:

    start_time = time.process_time()
    response = retrieval_chain.invoke({"input": user_prompt})
    st.write("Response time:", round(time.process_time() - start_time, 2), "seconds")

    # Display answer
    st.write(response["answer"])

    # Display document similarity
    with st.expander("Document Similarity Search"):
        for i, doc in enumerate(response["context"]):
            st.write(doc.page_content)
            st.write("------------------------")