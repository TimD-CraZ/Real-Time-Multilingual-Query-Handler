🏠 Local AI Multilingual Query Handler

This is a private, real-time customer support tool built with Python and Streamlit. It uses Ollama to run a powerful AI model (Llama 3.2) directly on your computer.

The app automatically detects the language of incoming customer queries, translates them into English, and intelligently routes them to the correct department (e.g., Billing, Technical Support) without sending any data to the cloud.

Features

100% Local & Private: Runs entirely on your machine. No data is sent to OpenAI or Google.

Smart Routing: Uses AI reasoning to understand the intent of the message, not just keyword matching.

Auto-Translation: Instantly translates foreign languages (French, Hindi, Spanish, etc.) into English for your support team.

Zero Cost: No API keys or credit card required after setup.

Interactive UI: Simple dashboard built with Streamlit.

Project Structure

Your project folder must be organized as follows for the application to run correctly:

local_query_handler/
│
├── Translator.py               # The main Streamlit interface & AI logic
│
└── README.md            # This documentation file


Prerequisites

Before running the Python code, you must have the "AI Brain" installed.

Download Ollama: Go to ollama.com and install it for your OS (Windows/Mac/Linux).

Download the Model: Open your terminal and run this command to get the Llama 3.2 model (approx. 2GB):

ollama pull llama3.2


Installation

1. Install the required libraries

You need the interface library (Streamlit) and the connector for the AI (Ollama).

pip install streamlit ollama


How to Run the App Locally

1. Start Ollama:
Ensure the Ollama app is running in the background. You should see the llama icon in your taskbar.

2. Run the Streamlit Application:
Open your terminal inside the project folder and run:

python -m streamlit run Translator.py


3. Open the Dashboard:
The terminal will show that the server is running. A new tab in your web browser will open automatically at:
http://localhost:8501

How It Works

This project uses a Local Client-Server architecture:

The Front-End (Streamlit):

Translator.py creates the web interface.

It captures the user's raw text input in any language.

The Back-End (Ollama & Llama 3.2):

When you click "Process Locally," Python sends the text to your local Ollama server (running on port 11434).

The Llama 3.2 model acts as the intelligent agent. It follows a strict system prompt to:

Detect the language.

Translate the meaning to English.

Categorize the issue (Billing vs. Technical).

Draft a polite response.

The result is returned as structured JSON data, which Translator.py parses and displays on the screen.