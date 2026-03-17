# import streamlit as st
# from langchain_groq import ChatGroq
# from langchain.chains import LLMMathChain, LLMChain
# from langchain.prompts import PromptTemplate
# from langchain_community.utilities import WikipediaAPIWrapper
# from langchain.agents.agent_types import AgentType
# from langchain.agents import Tool, initialize_agent
# from langchain.callbacks import StreamlitCallbackHandler

# # Set up the streamlit page 
# st.set_page_config(page_title="Math Problem Solver & Data Search Assistant", page_icon="🧮")
# st.title("🧮 Math Problem Solver & Assistant")
# st.subheader("Solve word problems and search for information")

# # Set up the groq api key
# groq_api_key = st.sidebar.text_input("Groq API Key", type="password")

# # Early validation 
# if not groq_api_key:
#     st.info("👆 Please enter your Groq API key in the sidebar")
#     st.stop()

# @st.cache_resource
# def get_model(_api_key):
#     return ChatGroq(groq_api_key=_api_key, model_name='openai/gpt-oss-20b')  # Fixed model name

# @st.cache_resource
# def get_wikipedia_tool():
#     wikipedia_wrapper = WikipediaAPIWrapper()
#     return Tool(
#         name="Wikipedia",
#         func=wikipedia_wrapper.run,
#         description="Wikipedia tool to search for answers to questions"
#     )

# @st.cache_resource
# def get_math_tool(_model):
#     # Use LLMMathChain properly for calculations
#     math_chain = LLMMathChain.from_llm(llm=_model, verbose=False)
#     return Tool(
#         name="Calculator",
#         func=math_chain.run,
#         description="A tool for solving mathematical calculations and equations. Input should be a math problem."
#     )

# @st.cache_resource
# def get_reasoning_tool(_model):
#     prompt_template = """
#     You are an expert math problem solver. Given a word problem, break it down step by step:
    
#     1. Identify what is being asked
#     2. Extract the relevant numbers and relationships
#     3. Set up the mathematical operations needed
#     4. Solve step by step
#     5. Provide the final answer with units if applicable
    
#     Problem: {question}
    
#     Solution:
#     """
#     prompt = PromptTemplate(input_variables=["question"], template=prompt_template)
#     reasoning_chain = LLMChain(llm=_model, prompt=prompt)
#     return Tool(
#         name="Word_Problem_Solver",
#         func=reasoning_chain.run,
#         description="Solve word problems by breaking them down into logical steps"
#     )

# @st.cache_resource
# def create_agent(_model):
#     tools = [
#         get_wikipedia_tool(), 
#         get_math_tool(_model), 
#         get_reasoning_tool(_model)
#     ]  # Removed trailing comma that created tuple
    
#     return initialize_agent(
#         tools=tools,
#         llm=_model,
#         agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,  # Fixed parameter name
#         max_iterations=3,
#         handle_parsing_errors=True,  # Fixed parameter name
#         verbose=False
#     )

# # Chat interface
# if "messages" not in st.session_state:
#     st.session_state.messages = [
#         {
#             "role": "assistant",
#             "content": "👋 Hi! I can help you solve math word problems and search for information. What would you like to work on?"
#         }
#     ]

# # Display chat history
# for msg in st.session_state.messages:
#     st.chat_message(msg["role"]).write(msg["content"])

# # Function to generate response
# def generate_response(user_question, callback=None):
#     try:
#         model = get_model(groq_api_key)
#         agent = create_agent(model)
#         config = {"callbacks": [callback]} if callback else {}
#         response = agent.invoke({"input": user_question}, config=config)
#         return response.get("output", "I couldn't get any response")
#     except Exception as e:
#         return f"Error generating response: {str(e)}"

# if user_query := st.chat_input(placeholder="Enter the question you want to ask"):
#     # Add user message
#     st.session_state.messages.append({
#         "role": "user",
#         "content": user_query
#     })
#     st.chat_message("user").write(user_query)

#     # Generate assistant response
#     with st.chat_message("assistant"):
#         with st.spinner("🤔 Thinking..."):
#             streamlit_callbacks = StreamlitCallbackHandler(
#                 st.container(), 
#                 expand_new_thoughts=True,
#                 collapse_completed_thoughts=True
#             )
            
#             response = generate_response(user_query, streamlit_callbacks)
            
#             # Add assistant message to session state
#             st.session_state.messages.append({
#                 "role": "assistant",
#                 "content": response
#             })
            
#             st.write(response)

import streamlit as st
import re
from langchain_groq import ChatGroq
from langchain.chains import LLMMathChain
from langchain.prompts import PromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper

# Set up the streamlit page 
st.set_page_config(page_title="Math Problem Solver & Data Search Assistant", page_icon="🧮")
st.title("🧮 Math Problem Solver & Assistant")
st.subheader("Solve word problems and search for information")

# Set up the groq api key
groq_api_key = st.sidebar.text_input("Groq API Key", type="password")

# Early validation 
if not groq_api_key:
    st.info("👆 Please enter your Groq API key in the sidebar")
    st.stop()

@st.cache_resource
def get_model(_api_key):
    return ChatGroq(
        groq_api_key=_api_key, 
        model_name='openai/gpt-oss-20b',
        temperature=0.1
    )

@st.cache_resource
def get_math_chain(_model):
    return LLMMathChain.from_llm(llm=_model, verbose=False)

@st.cache_resource
def get_wikipedia():
    return WikipediaAPIWrapper()

# Chat interface
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "👋 Hi! I can help you solve math word problems and search for information. What would you like to work on?"
        }
    ]

# Display chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

def classify_and_respond(question):
    """Classify the question and route to appropriate handler"""
    model = get_model(groq_api_key)
    
    # Create a classifier prompt
    classifier_prompt = f"""
    Classify this question into one of these categories:
    1. MATH - Contains numbers, calculations, or word problems requiring arithmetic
    2. WIKIPEDIA - Asking for factual information, definitions, or general knowledge
    3. REASONING - Complex word problems that need step-by-step logical breakdown
    
    Question: {question}
    
    Category (respond with just one word - MATH, WIKIPEDIA, or REASONING):
    """
    
    classification = model.invoke(classifier_prompt).content.strip().upper()
    
    if "MATH" in classification:
        return solve_math_problem(question)
    elif "WIKIPEDIA" in classification:
        return search_wikipedia(question)
    else:
        return solve_reasoning_problem(question)

def solve_math_problem(question):
    """Handle mathematical calculations"""
    try:
        math_chain = get_math_chain(get_model(groq_api_key))
        result = math_chain.invoke({"question": question})
        return f"**Math Solution:**\n{result['answer']}"
    except Exception as e:
        return solve_reasoning_problem(question)  # Fallback to reasoning

def search_wikipedia(question):
    """Search Wikipedia for information"""
    try:
        wikipedia = get_wikipedia()
        result = wikipedia.run(question)
        return f"**Wikipedia Information:**\n{result[:1000]}{'...' if len(result) > 1000 else ''}"
    except Exception as e:
        return f"Wikipedia search failed: {str(e)}"

def solve_reasoning_problem(question):
    """Handle complex word problems with step-by-step reasoning"""
    model = get_model(groq_api_key)
    
    reasoning_prompt = f"""
    You are an expert problem solver. For the given question, provide a clear, step-by-step solution:

    1. First, identify what is being asked
    2. Extract the relevant information and numbers
    3. Set up the problem logically
    4. Solve step by step
    5. Provide the final answer with appropriate units

    Question: {question}

    Solution:
    """
    
    try:
        response = model.invoke(reasoning_prompt)
        return f"**Step-by-Step Solution:**\n{response.content}"
    except Exception as e:
        return f"Error solving problem: {str(e)}"

if user_query := st.chat_input(placeholder="Enter your math problem or question..."):
    # Add user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })
    st.chat_message("user").write(user_query)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("🤔 Thinking..."):
            try:
                response = classify_and_respond(user_query)
            except Exception as e:
                response = f"❌ Error: {str(e)}"
            
            # Add assistant message to session state
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })
            
            st.write(response)

# Sidebar with examples
with st.sidebar:
    st.markdown("### 💡 Example Questions")
    
    examples = [
        "I have 12 apples, gave away 3, ate 2. How many left?",
        "What is 15% of 240?",
        "What is the capital of France?",
        "Calculate: (25 + 15) × 2 - 10",
        "A rectangle is 8m by 5m. What's the area?"
    ]
    
    for i, example in enumerate(examples, 1):
        if st.button(f"Try Example {i}", key=f"example_{i}"):
            # Add the example as if user typed it
            st.session_state.messages.append({
                "role": "user", 
                "content": example
            })
            st.rerun()