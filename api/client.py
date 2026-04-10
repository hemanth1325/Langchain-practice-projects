# import requests
# import streamlit as st

# def get_openai_response(input_text):
#     response= requests.post("http://localhost:8000/essay/invoke", 
#     json={
#         "input": {"topic": input_text}}
#     )
#     return response.json()['output']

# def get_ollama_response(input_text):
#     response= requests.post("http://localhost:8000/essay/invoke", 
#     json={
#         "input": {"topic": input_text}}
#     )
#     return response.json()['output']

# st.title("Longchain demo with Ollama and OpenAI")
# input_text = st.text_input("Enter a topic for the essay:")
# input_text1 = st.text_input("Enter a topic for the poem:")


# if input_text:
#     st.write(get_ollama_response(input_text))
# if input_text1:

#     st.write(get_ollama_response(input_text1))







import requests
import streamlit as st

def safe_post(url, payload):
    try:
        response = requests.post(url, json=payload)
        if response.status_code == 200:
            return response.json().get('output', "No output found.")
        else:
            return f"Error {response.status_code}: {response.text}"
    except Exception as e:
        return f"Request failed: {e}"

def get_openai_response(topic):
    # input must be a dict matching the prompt variables
    return safe_post("http://localhost:8000/essay/invoke", {"input": {"topic": topic}})

def get_ollama_response(topic):
    # input must be a dict matching the prompt variables
    return safe_post("http://localhost:8000/poem/invoke", {"input": {"topic": topic}})

st.title("LangChain demo with Ollama and OpenAI")

essay_topic = st.text_input("Enter a topic for the essay:")
poem_topic = st.text_input("Enter a topic for the poem:")

if essay_topic:
    st.write(get_openai_response(essay_topic))
if poem_topic:
    st.write(get_ollama_response(poem_topic))