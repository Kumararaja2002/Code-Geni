import streamlit as st
import requests
import json

# API details
url = "http://localhost:11434/api/generate"
headers = {'Content-Type': 'application/json'}

# Initialize session state for history
if 'history' not in st.session_state:
    st.session_state.history = []

# Title
st.title("CodeGeni Chatbot")

# Text input
user_input = st.text_area("Enter your prompt", height=150)

# Button to submit
if st.button("Generate Response"):
    if user_input:
        st.session_state.history.append(user_input)
        final_prompt = '\n'.join(st.session_state.history)

        data = {
            'model': 'CodeGeni',
            'prompt': final_prompt,
            'stream': False
        }

        response = requests.post(url, headers=headers, data=json.dumps(data))

        if response.status_code == 200:
            response_data = json.loads(response.text)
            actual_response = response_data['response']
            st.markdown("### Response:")
            st.write(actual_response)
        else:
            st.error(f"Error: {response.text}")
