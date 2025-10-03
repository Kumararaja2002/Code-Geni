# 🤖 CodeGeni Chatbot with Streamlit

This project is a simple Streamlit-based chatbot interface for interacting with a locally hosted CodeGeni LLM API. It supports prompt history and displays responses from the model in a clean UI.

## 🚀 Features

- Chatbot interface using Streamlit
- Sends prompts to a local CodeGeni API
- Maintains conversation history
- Displays model responses interactively

## 🧠 Technologies Used

- Streamlit
- Python
- requests
- JSON
- Local LLM API (CodeGeni)

## 📁 File Structure

- `app.py`: Main Streamlit application

## 🔐 Environment Variables

No environment variables are required. Ensure the local API is running at:
http://localhost:11434/api/generate

## Steps to Integrate the Model

#### 1. Run the CodeGeni Model Locally
Your app sends requests to:
```
http://localhost:11434/api/generate
```
So, you must:

Download and install the CodeGeni model (likely via Ollama or a similar local LLM runner).
Run it using a command like:
```
ollama run codegeni
```

#### 2. Ensure the API is Running
Once the model is running, it should expose an endpoint at:
```
http://localhost:11434/api/generate
```

## 🛠️ How to Run

1. **Clone the repository:**

```bash
git clone https://github.com/yourusername/codegeni-chatbot.git
cd codegeni-chatbot
```

2. Install dependencies:

```
pip install -r requirements.txt
```

3. Ensure your local CodeGeni API is running.
   
4. Run the Streamlit app:
```
streamlit run app.py
```
