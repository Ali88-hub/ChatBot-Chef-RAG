import streamlit as st

from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.chat_engine import CondensePlusContextChatEngine

from src.model_loader import get_embedding_model, initialise_llm
from src.engine import get_chat_engine


# ------ BOT INITIALISATION ------ #

@st.cache_resource
def initialise_bot() -> CondensePlusContextChatEngine:
    llm: Groq = initialise_llm()
    embed_model: HuggingFaceEmbedding = get_embedding_model()
    chat_engine: CondensePlusContextChatEngine = get_chat_engine(llm, embed_model)
    return chat_engine


bot: CondensePlusContextChatEngine = initialise_bot()


# ------ STREAMLIT INTERFACE ------ #

st.title("Cooking Expert")

# --- Chat History ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# --- CHATBOT ---
if user_message := st.chat_input("Say hello!"):

    # Show user message
    with st.chat_message("user"):
        st.markdown(user_message)

    st.session_state.messages.append(
        {"role": "user", "content": user_message}
    )

    # Bot response
    with st.chat_message("assistant"):
        with st.spinner("Please wait while the bot searches the book for sources..."):
            streaming_response = bot.stream_chat(user_message)

            # Create placeholder for streaming text
            response_placeholder = st.empty()
            full_response = ""
            
            for chunk in streaming_response.response_gen:
                full_response += chunk
                response_placeholder.markdown(full_response + "▌")  # Blinking cursor effect
            
            # Final response without cursor
            response_placeholder.markdown(full_response)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": full_response}
    )