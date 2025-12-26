#import os
import streamlit as st
#from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.globals import set_debug


st.title("Ask a question")

set_debug(True)

# Load environment variables
#load_dotenv()
#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Page title

with st.sidebar:
    st.title("Provide your API Key")
    OPENAI_API_KEY = st.text_input ("OpenAI API key",type="password")

if not OPENAI_API_KEY:
    st.info("Enter your OpenAI API Key to continue.")
    st.stop()

# Initialize session state
if "answered" not in st.session_state:
    st.session_state.answered = False

if "last_question" not in st.session_state:
    st.session_state.last_question = ""

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-4o",
    api_key=OPENAI_API_KEY
)

# User input
question = st.text_input("Enter your question")

# Logic
if  question != st.session_state.last_question:
    st.session_state.last_question = question
    st.session_state.answered = True

    st.write("🔁 RUN QUESTION")
    response = llm.invoke(question)
    st.write(response.content)

# UI before question
if not st.session_state.answered:
    st.write("🔁 Berore A QUESTION")
