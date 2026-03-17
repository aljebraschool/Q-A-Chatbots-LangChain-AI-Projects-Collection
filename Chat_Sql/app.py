from turtle import mode
import streamlit as st
from pathlib import Path
from langchain.agents import create_sql_agent
from langchain.sql_database import SQLDatabase
from langchain.agents.agent_types import AgentType
from langchain.callbacks import StreamlitCallbackHandler
from langchain.agents.agent_toolkits import SQLDatabaseToolkit
from sqlalchemy import create_engine
import sqlite3
from langchain_groq import ChatGroq


st.set_page_config(page_title = "Chat with SQL Database", page_icon = ":computer:")
st.title("Chat with SQL Database")

#sidebar input
db_type = st.sidebar.selectbox("Database", ["SQLite (student database - Local)", "MYSQL"])
api_key = st.sidebar.text_input("Groq API Key", type = "password")


# MySQL inputs (only show if MySQL selected)
my_sql_config = {}
if db_type == "MYSQL":
    my_sql_config = {
        "host": st.sidebar.text_input("MYSQL Host"),
        "user": st.sidebar.text_input("User Name"),
        "password": st.sidebar.text_input("MYSQL password", type = "password"),
        "database":st.sidebar.text_input("MYSQL Database")
    }

if not api_key:
    st.info("Please provide your groq api key")
    st.stop()

if db_type == "MYSQL" and not all (my_sql_config.values()):
    st.info("Please fill all MYSQL connection details")
    st.stop()

@st.cache_resource(ttl = "2hr")
def get_database(db_type, **my_sql_config):
    if db_type == "SQLite (student database - Local)":
        db_path = Path(__file__).parent/"student_database.db"
        creator = lambda : sqlite3.connect(f"file:{db_path}?mode=ro", uri = True)
        return SQLDatabase(create_engine("sqlite:///", creator = creator))
    else:
        # conn_str = f"mysql+pymysql://{my_sql_config['user']:{my_sql_config['password']}}@{my_sql_config['host']}/{my_sql_config['database']}"
        conn_str = f"mysql+pymysql://{my_sql_config['user']}:{my_sql_config['password']}@{my_sql_config['host']}/{my_sql_config['database']}"
        return SQLDatabase(create_engine(conn_str))

@st.cache_resource
def get_model(api_key):
    return ChatGroq(groq_api_key = api_key, model_name = 'gemma2-9b-it', streaming=True)

# Initialize components
try:
    model = get_model(api_key)
    database = get_database(db_type, **my_sql_config)

    st.success("Connection Successful")

    # Create agent
    @st.cache_resource
    def get_agent(_model, _database):
        toolkit = SQLDatabaseToolkit(db = database, llm = model)
        return create_sql_agent(
            llm = model,
            toolkit = toolkit, 
            verbose = True,
            agent_type = AgentType.ZERO_SHOT_REACT_DESCRIPTION
        )
    agent = get_agent(model, database)
    
except Exception as e:
    st.error(f"Connection Failed: {str(e)}")



# Chat interface
if "messages" not in st.session_state or st.sidebar.button("clear message history"):
    st.session_state['messages'] = [
        {
            "role": "assistant", 
            "content": "How can I help you?"
        }
    ]

for msg in st.session_state.messages:
    st.chat_message(msg['role']).write(msg['content'])

if user_query := st.chat_input(placeholder = "Ask me anything about the database"):
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })
    st.chat_message("user").write(user_query)

    with st.chat_message("assistant"):
        streamlit_callbacks = StreamlitCallbackHandler(st.container())
        response = agent.run(user_query, callbacks = [streamlit_callbacks])
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
        st.write(response)