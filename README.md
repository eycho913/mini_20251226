# News Analysis Chatbot

This project is a web-based chatbot that summarizes and analyzes the sentiment of news articles from a given URL. It's built with a Python backend using FastAPI and a React frontend.

## Technology Stack

-   **Backend**:
    -   Python 3.10+
    -   FastAPI
    -   Uvicorn
    -   Hugging Face Transformers (for summarization and sentiment analysis)
    -   Newspaper3k (for article scraping)
    -   KoNLPy (for Korean NLP)
-   **Frontend**:
    -   React (with TypeScript)
    -   HTML/CSS

## Project Structure

```
/
|-- backend/
|   |-- app/
|   |   |-- main.py         # FastAPI app and endpoints
|   |   |-- models.py       # Pydantic data models
|   |   |-- services/
|   |       |-- nlp_service.py # Core NLP logic
|   |-- requirements.txt    # Python dependencies
|   |-- venv/               # Python virtual environment
|
|-- frontend/
|   |-- public/
|   |   |-- index.html      # Main HTML file
|   |-- src/
|   |   |-- App.tsx         # Main React component
|   |   |-- Chat.css        # Styles for the chat UI
|   |   |-- index.tsx       # React entry point
|   |-- package.json        # Node.js dependencies
|
|-- README.md               # This file
```

## Setup and Installation

### Backend

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # Create the virtual environment (if not already created)
    python -m venv venv

    # Activate the virtual environment
    # On Windows
    .\venv\Scripts\activate
    # On macOS/Linux
    source venv/bin/activate
    ```

3.  **Install the required Python packages:**
    ```bash
    pip install -r requirements.txt
    ```

### Frontend

1.  **Navigate to the frontend directory:**
    ```bash
    cd frontend
    ```

2.  **Install the required Node.js packages:**
    ```bash
    npm install
    ```

## How to Run the Application

You need to have two terminals open, one for the backend and one for the frontend.

### 1. Run the Backend Server

-   In the first terminal, navigate to the `backend` directory and run:
    ```bash
    uvicorn app.main:app --reload
    ```
-   The backend server will start on `http://127.0.0.1:8000`.
-   **Note**: The first time you run this, it will download the NLP models, which can take several minutes and consume significant memory.

### 2. Run the Frontend Application

-   In the second terminal, navigate to the `frontend` directory and run:
    ```bash
    npm start
    ```
-   The React development server will start, and your browser should automatically open to `http://localhost:3000`.

### 3. Use the Chatbot

-   Open `http://localhost:3000` in your browser.
-   Paste a Korean news article URL into the input box and press Enter or click Send.
-   The chatbot will display the article's summary and sentiment analysis.
