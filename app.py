import streamlit as st
import os
from dotenv import load_dotenv
from engine import get_chat_engine

# Load environment variables
load_dotenv()

st.set_page_config(page_title="Indian Lawyer AI", page_icon="⚖️", layout="centered")

st.title("⚖️ Indian Lawyer AI")
st.info("Welcome! I am an AI assistant trained on Indian legal documents. Ask me anything.")

# Initialize Chat Engine
if "chat_engine" not in st.session_state:
    try:
        with st.spinner("Initializing AI Engine..."):
            st.session_state.chat_engine = get_chat_engine()
    except Exception as e:
        st.error(f"Error initializing engine: {e}. Please make sure you have ingested documents.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What is your legal question?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Get response from AI
    if "chat_engine" in st.session_state:
        with st.chat_message("assistant"):
            # Use stream_chat for faster feedback
            response_placeholder = st.empty()
            full_response = ""
            
            # Initiate streaming
            response_obj = st.session_state.chat_engine.stream_chat(prompt)
            
            # Stream the response
            for token in response_obj.response_gen:
                full_response += token
                response_placeholder.markdown(full_response + "▌")
            
            # Final response without cursor
            response_placeholder.markdown(full_response)
            
            # Optional: Display Sources
            if response_obj.source_nodes:
                with st.expander("View Source Documents"):
                    for node in response_obj.source_nodes:
                        st.write(f"**Score:** {node.score:.4f}")
                        st.write(node.text)
                        st.divider()

        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": full_response})
    else:
        st.error("AI Engine is not initialized. Please check logs.")
