# Local LLM Assistant

A multi-file Gradio web app powered by Ollama local LLMs. Features chat interface with model switching, conversation history, and customizable backend.

## 🎯 What This Project Does

- **Chat Interface**: Type messages → Get AI responses instantly
- **Model Switching**: Choose different AI brains (Llama, Mistral, etc.)
- **Conversation History**: See your full chat history
- **100% Local**: No cloud, no data sent anywhere
- **Clean Code**: Organized into 4 files for easy understanding

## 🛠️ Perfect For
- Learning AI development
- Privacy-conscious chatbots
- Offline AI experimentation
- Portfolio projects

## 📋 Prerequisites (What You Need)

### 1. Python 3.8+
python --version
If not installed: [Download Python](https://python.org/downloads)

### 2. Ollama (AI Models)
1. Download: [ollama.com/download](https://ollama.com/download)
2. Install and run: `ollama`
3. Pull a model: `ollama pull llama3.2`

### 3. 8GB+ RAM recommended


## 🚀 Quick Start (5 Minutes)

### Step 1: Clone & Setup
git clone https://github.com/sv8939/local-llm-assistant.git
cd local-llm-assistant
### Step 2: Install Dependencies
pip install -r requirements.txt

### Step 3: Download AI Model
ollama pull llama3.2
### Step 4: Run the App
python app.py
### Step 5: Open Browser
Go to: `http://127.0.0.1:7860`

**That's it! 🎉 Chat away!**


## 🔧 Customization

### Change AI Model
Edit `config.py`:
AVAILABLE_MODELS = ["llama3.2", "phi3"]
DEFAULT_MODEL = "llama3.2"



