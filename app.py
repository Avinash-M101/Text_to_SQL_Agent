
import streamlit as st
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent

from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)


# 1. Page Configuration

st.set_page_config(
    page_title="Gemini SQL Agent",
    page_icon="💬",
    layout="wide"
)

st.title("Gemini SQL Agent")
st.write("Ask questions about your database using natural language.")


# 2. Gemini API Key

google_api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
)

if google_api_key:
    os.environ["GOOGLE_API_KEY"] = google_api_key


# 3. Database Connection

db_path = "Chinook.db"

if not os.path.exists(db_path):
    st.error("Chinook.db not found. Please add the database file.")
    st.stop()

db = SQLDatabase.from_uri(f"sqlite:///{db_path}")


# 4. Create Gemini SQL Agent

@st.cache_resource
def load_agent():

    model = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite"
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an agent designed to interact with a SQL database.

Given an input question, create a syntactically correct SQLite query.

Use the available SQL tools to inspect tables, check queries, and execute SQL.

Only use the information returned by the tools.

Do not make any DML statements such as INSERT, UPDATE or DELETE.

If the question is unrelated to the database, return I don't know."""),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad")
    ])

    agent = create_sql_agent(
        llm=model,
        db=db,
        agent_type="tool-calling",
        prompt=prompt,
        verbose=True
    )

    return agent


# 5. Initialize Chat History

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


# 6. Display Previous Messages

for msg in st.session_state.chat_history:

    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# 7. User Chat Input

user_msg = st.chat_input(
    "Ask something about your database..."
)


# 8. Process User Question

if user_msg:

    if not google_api_key:

        st.error("Please enter your Gemini API Key.")

    else:

        st.session_state.chat_history.append({
            "role": "user",
            "content": user_msg
        })

        with st.chat_message("user"):
            st.write(user_msg)

        with st.chat_message("assistant"):

            with st.spinner("Gemini is analyzing your database..."):

                try:

                    agent = load_agent()

                    response = agent.invoke({
                        "input": user_msg
                    })

                    answer = response["output"]

                    if isinstance(answer, list):
                        answer = "\n".join(
                            item["text"]
                            for item in answer
                            if isinstance(item, dict)
                            and item.get("type") == "text"
                        )

                    st.write(answer)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:

                    error_message = f"Error: {str(e)}"

                    st.error(error_message)

                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": error_message
                    })
