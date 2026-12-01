


#  PERSONAL CHATBOT

a simple AI-powered chatbot built using **Ollama, LangChain, and Streamlit**. It uses an open-source LLM to generate conversational responses locally, providing users with a personal AI companion.

## 🏗️ Architecture

The application connects Ollama with LangChain components and a Streamlit interface to process user queries and generate responses.

<img width="440" height="242" alt="Screenshot 2026-12-01 104401" src="https://github.com/user-attachments/assets/6f343e8e-1a85-40b0-80db-7a7a9ad73fc0" />


## 🛠️ Technologies Used

- **Python** – Core programming language
- **Ollama** – Runs the open-source LLM locally
- **Llama 3.2 (1B)** – Language model used for generating responses
- **LangChain** – Connects the model, prompt template, chain, and output parser
- **Streamlit** – Builds the interactive chatbot interface
- **Jupyter Notebook** – Used for creating the Python application

## ⚙️ How It Works

1. The user enters a question through the Streamlit interface.
2. The Prompt Template structures the user query.
3. LangChain passes the formatted prompt to the Ollama LLM.
4. The LLM generates a response using the Llama 3.2 (1B) model.
5. The Output Parser processes the generated response.
6. Streamlit displays the response to the user.

## 🚀 Installation & Execution

### 1. Install Ollama

Download and install Ollama from [ollama.com](https://ollama.com/).

### 2. Download the Llama model in Terminal

```bash
ollama pull llama3.2:1b
```

### 3. Install required Python packages 
```
pip install langchain-community langchain-core streamlit
```

### 4. Save the file and Run the application 

```
python -m streamlit run ollama_chatbot.py
```


## **🖥️ Application Output**

The Streamlit interface allows users to enter questions and receive AI-generated conversational responses.

<img width="959" height="554" alt="Screenshot 2026-12-01 122831" src="https://github.com/user-attachments/assets/b2af8fc7-bf17-43ab-a7cd-f53bd5c605ae" />


## ✨ More points to Know: 

1. This Implementation does not store the previous conversations memory like chatgpt or claude

2. The model used in this implementation is open source and running on local system

3. you can customize the system prompt as your wish (I customized it as a personal assist chatbot named sparkle)

4. you can choose the model based on the CPU and GPU capacity of your system (for example: a system of 8GB RAM and 4GB GPU you can choose model with 1B parameter or max of 3B parameter). 
