# ChatBotrSutra 🤖📊

**ChatBotrSutra** is a powerful "Chat with Data" web application that empowers users to query their MySQL databases using natural language. It leverages Google's advanced **Gemini 2.5 Flash** AI models to translate human questions into SQL queries, execute them, and interpret the results back into plain English.

Designed for seamless integration into business intelligence tools like Power BI, it features a stunning, responsive React frontend and a robust Flask backend.

---

## ✨ Features

*   **Natural Language Querying**: Ask questions like "What is the total revenue?" or "Show me sales in the North region" without writing a single line of SQL.
*   **Dual-LLM Architecture**:
    *   **LLM #1 (SQL Generator)**: Converts your text into precise, read-only SQL queries (`SELECT` only).
    *   **LLM #2 (Data Analyst)**: Interprets the raw database results and provides a concise, business-friendly summary.
*   **Secure & Safe**: Automatically blocks modification queries (`INSERT`, `UPDATE`, `DELETE`) to protect your data.
*   **Modern UI**: Built with React, Tailwind CSS, and Framer Motion for a premium, animated chat experience.
*   **Real-time Feedback**: Visual loading states and error handling.

---

## 🏗️ Tech Stack

### **Frontend**
*   **Framework**: React (Vite)
*   **Styling**: Tailwind CSS (v4)
*   **Animations**: Framer Motion
*   **Icons**: Lucide React
*   **HTTP Client**: Axios

### **Backend**
*   **Server**: Flask (Python)
*   **Database Integration**: mysql-connector-python
*   **AI Integration**: Google Generative AI (`gemini-2.5-flash`)
*   **Environment Management**: python-dotenv

### **Database**
*   **System**: MySQL
*   **Database Name**: `sales_db`

---

## 🚀 Step-by-Step Setup Guide

Follow these instructions to get the project running locally on your machine.

### 1. Prerequisites
Ensure you have the following installed:
*   [Python 3.8+](https://www.python.org/downloads/)
*   [Node.js 16+](https://nodejs.org/en/download/)
*   [MySQL Server](https://dev.mysql.com/downloads/installer/)
*   A Google [Gemini API Key](https://aistudio.google.com/app/apikey)

### 2. Database Setup
1.  Open your terminal or MySQL Workbench.
2.  Log in to MySQL:
    ```bash
    mysql -u root -p
    ```
3.  Run the initialization script located in the `Backend` folder to create the database and dummy data:
    ```sql
    source d:/ChatBotrSutra/Backend/db_init.sql;
    ```
    *(Alternatively, copy and paste the contents of `Backend/db_init.sql` into your SQL query runner).*

### 3. Backend Setup
1.  Navigate to the backend directory:
    ```bash
    cd Backend
    ```
2.  Create a virtual environment (standard practice):
    *   **Windows**:
        ```bash
        python -m venv venv
        .\venv\Scripts\activate
        ```
    *   **Mac/Linux**:
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Configure Environment Variables:
    *   Create a new file named `.env` in the `Backend` folder.
    *   Copy the content from `.env.example` to `.env`.
    *   **Crucial**: Replace `your_gemini_api_key_here` with your actual key.
    *   Update `DB_PASSWORD` if your MySQL root password is not `password`.
5.  Start the Server:
    ```bash
    python app.py
    ```
    You should see `Running on http://127.0.0.1:5000`.

### 4. Frontend Setup
1.  Open a new terminal window and navigate to the frontend directory:
    ```bash
    cd Frontend
    ```
2.  Install Node dependencies:
    ```bash
    npm install
    ```
3.  Start the development server:
    ```bash
    npm run dev
    ```
4.  Open the link shown (usually `http://localhost:5173`) in your browser.

---

## 🎮 How to Use

1.  Open the web application in your browser.
2.  In the chat input box at the bottom, type a question related to your sales data.
    *   *Example 1*: "What is the total revenue?"
    *   *Example 2*: "List all products sold in the North region."
    *   *Example 3*: "Which region has the highest sales?"
3.  Press **Enter** or click the **Send** button.
4.  Wait a moment for the AI to process your request. It will generate a SQL query, fetch the data, and display the answer.

---

## 🔧 Troubleshooting

*   **"Database connection failed"**:
    *   Check if your MySQL server is running.
    *   Verify your `DB_USER` and `DB_PASSWORD` in `Backend/.env` matches your local MySQL credentials.
*   **"Error generating SQL"**:
    *   Ensure your `GEMINI_API_KEY` is correct.
    *   Check your internet connection.
*   **Frontend errors**:
    *   Ensure the backend is running on port 5000.
    *   Check the browser console (F12) for detailed error messages.

---

## © Copyright

**All rights reserved © ChatBotrSutra**
