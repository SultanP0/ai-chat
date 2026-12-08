# AI Chat

A full stack chat app where you talk to an AI that runs locally on your own computer.

## Features

- Chat with an AI model (Llama 3.2) running locally through Ollama
- The AI remembers the conversation
- Chat history is saved in a SQLite database
- Clear Chat button to start over
- Press Enter or click Send

## Tech Stack

- **Frontend:** React (Vite)
- **Backend:** Python, Flask, Flask-CORS
- **Database:** SQLite
- **AI:** Ollama with the `llama3.2:1b` model

## How to Run

1. Install [Ollama](https://ollama.com) and download the model:
   ```
   ollama pull llama3.2:1b
   ```

2. Start the backend:
   ```
   pip install flask flask-cors requests
   python app.py
   ```

3. Start the frontend:
   ```
   cd frontend
   npm install
   npm run dev
   ```

4. Open http://localhost:5173