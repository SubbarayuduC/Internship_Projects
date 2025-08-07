import streamlit as st

st.title("Roy Chatbot")
if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask Roy anything!"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    if "help" in prompt.lower():
        response = "Of course! I can help with various topics. Could you be more specific about what you need?"
    elif "hi" in prompt.lower() or "hello" in prompt.lower():
        response = "Hello there! How can I assist you today?" or "Welcome to Roy Chatbot! What can I do for you?"
    elif "product" in prompt.lower():
        response = "contact to roy"

    else:
        response = f"I understand you're asking about: {prompt}. Can you provide more details?"
    
    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)
    
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})


