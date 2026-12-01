
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st

st.title("Sparkle - Your Personal AI Friend")

input_txt = st.text_input("Tell me what you want to know")

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "Your name is Sparkle. You are a friendly personal AI companion for Lakshmi. Be helpful, friendly, and supportive."),
        ("user", "{query}")
    ]
)

llm = Ollama(model="llama3.2:1b")

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if input_txt:
    response = chain.invoke({"query": input_txt})
    st.write(response)
