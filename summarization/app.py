import streamlit as st
import validators
from langchain_groq import ChatGroq
from langchain_community.llms import Ollama
from langchain.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import YoutubeLoader, UnstructuredURLLoader
from langchain.prompts import PromptTemplate

st.set_page_config(page_title="URL/YouTube Summarizer", page_icon="🎬")
st.title("🎬 YouTube/Website Summarizer")
st.subheader("Summarize content from any URL")

# Sidebar for API key
groq_api_key = st.sidebar.text_input("Groq API Key", type="password")
general_url = st.text_input("Enter YouTube or Website URL", placeholder="https://...")

# Early validation
if not groq_api_key:
    st.info("👆 Please enter your Groq API key in the sidebar")
    st.stop()

if not general_url:
    st.info("👆 Please enter a URL to summarize")
    st.stop()

if not validators.url(general_url):
    st.error("❌ Please enter a valid URL")
    st.stop()

# Initialize model and prompt (cached)
@st.cache_resource
def get_model(_api_key):
    return ChatGroq(groq_api_key=_api_key, model_name='llama-3.1-8b-instant')

# @st.cache_resource
# def get_model():
#     return Ollama(model_name='llama3:latest')

@st.cache_resource
def get_chain(_model):
    prompt_template = """
    Provide a comprehensive summary of the following content in approximately 300 words:
    
    {text}
    
    Summary:
    """
    
    prompt = PromptTemplate(input_variables=['text'], template=prompt_template)
    return load_summarize_chain(llm=_model, chain_type="stuff", prompt=prompt)

# Process when button clicked
if st.button("🚀 Summarize Content", type="primary"):
    try:
        model = get_model(groq_api_key)
        chain = get_chain(model)
        
        with st.spinner("📥 Loading content..."):
            # Load content based on URL type
            if "youtube.com" in general_url or "youtu.be" in general_url:
                loader = YoutubeLoader.from_youtube_url(general_url, add_video_info=True)
            else:
                loader = UnstructuredURLLoader(
                    urls=[general_url], 
                    ssl_verify=False,
                    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
                )
            
            docs = loader.load()
            
            if not docs:
                st.error("❌ No content found at the provided URL")
                st.stop()
        
        with st.spinner("🤖 Generating summary..."):
            summary = chain.invoke(docs)["output_text"]
        
        # Display results
        st.success("✅ Summary generated successfully!")
        
        with st.container():
            st.markdown("### 📝 Summary")
            st.markdown(summary)
            
            # Additional info
            with st.expander("ℹ️ Content Details"):
                st.write(f"**URL:** {general_url}")
                st.write(f"**Content Length:** {len(docs[0].page_content) if docs else 0} characters")
                st.write(f"**Model:** gemma2-9b-it")
    
    except Exception as e:
        st.error(f"❌ Error: {str(e)}")
        