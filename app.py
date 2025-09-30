import streamlit as st
from datetime import datetime
from test_inference import get_ai_response

st.set_page_config(page_title="🧠 LLM Playground", layout="wide")
st.title("🧠 LLM Playground")

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state['messages'] = []

model_version = st.selectbox(
    "Select Model Version:",
    ["mistralai/Mistral-7B-Instruct-v0.1", "mistralai/Mistral-7B-Instruct-v0.2"]
)

if st.button("Clear Chat"):
    st.session_state['messages'] = []

user_input = st.text_input("💬 Enter your question:")

if user_input:
    st.session_state['messages'].append({
        "role": "user",
        "content": user_input,
        "time": str(datetime.now())
    })

    with st.spinner("🤖 AI is typing..."):
        messages_for_api = [
            {"role": "system", "content": "You are a helpful assistant."}
        ] + [{"role": m['role'], "content": m['content']} for m in st.session_state['messages']]

        ai_response = get_ai_response(messages_for_api)

        st.session_state['messages'].append({
            "role": "assistant",
            "content": ai_response,
            "time": str(datetime.now())
        })

# Display chat history
for chat in st.session_state['messages']:
    timestamp = chat['time'].split('.')[0]
    if chat['role'] == "user":
        st.markdown(f"🧑 **You ({timestamp}):** {chat['content']}")
    else:
        st.markdown(f"🤖 **Bot ({timestamp}):** {chat['content']}")

# Export button 
if st.button("Export Chat"):
    with open("chat_history.txt", "w", encoding="utf-8") as file:
        for chat in st.session_state['messages']:
            role = "You" if chat['role'] == "user" else "Bot"   
            file.write(f"[{chat['time']}] {role}: {chat['content']}\n")
    st.success("✅ Chat history exported as chat_history.txt") 

