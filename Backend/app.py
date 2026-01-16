import os
import json
import sqlite3
import pandas as pd
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

app = Flask(__name__)
CORS(app)

# Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
EXCEL_FILE = "sales_data.xlsx"

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Global Database Connection (In-Memory SQLite)
# We use check_same_thread=False because we are reading predominantly
db_conn = sqlite3.connect(':memory:', check_same_thread=False)

def init_db():
    """Loads Excel data into the in-memory SQLite database."""
    try:
        if not os.path.exists(EXCEL_FILE):
            print(f"Warning: {EXCEL_FILE} not found. Database will be empty.")
            return

        df = pd.read_excel(EXCEL_FILE)
        # Ensure column names are stripped of whitespace and lowercased for consistency if needed
        # df.columns = df.columns.str.strip().str.lower()
        
        # Write to SQLite
        df.to_sql('sales', db_conn, index=False, if_exists='replace')
        print(f"Successfully loaded {len(df)} rows from {EXCEL_FILE} into SQLite.")
    except Exception as e:
        print(f"Error initializing database from Excel: {e}")

# Initialize DB on startup
init_db()

# --- LLM #1: SQL Generator ---
def generate_sql(user_question):
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    # Introspect schema dynamically if possible, or use hardcoded if structure is fixed
    # For now, we assume the same schema as the Excel file we generated
    schema_info = """
Table: sales
Columns:
id (integer)
date (text/date)
region (text)
product (text)
revenue (integer)
"""

    prompt = f"""You convert user questions into SQL queries for a SQLite database.

Rules:
- Dialect: SQLite.
- Generate only SELECT queries.
- Never generate INSERT, UPDATE, DELETE, DROP, ALTER.
- Use only the provided schema.
- If question cannot be answered, return exactly: CANNOT_ANSWER.
- Return only raw SQL. No markdown. No explanation.
- For questions about "available" or "list of" distinct values, use SELECT DISTINCT.
- For date extraction, use SQLite functions (e.g., strftime('%Y', date) for year).
- In query make sure the value in the columns of region and product the first letter should be in capital and rest following are small cases

Database schema:
{schema_info}

User question:
{user_question}
"""
    
    try:
        response = model.generate_content(prompt)
        sql_query = response.text.strip()
        
        # Clean up any markdown code blocks
        sql_query = sql_query.replace("```sql", "").replace("```", "").strip()
        
        print(f"Generated SQL: {sql_query}") # Debug print
        return sql_query
    except Exception as e:
        print(f"Error generating SQL: {e}")
        return None

# --- LLM #2: Answer Generator ---
def generate_natural_answer(user_question, sql_result):
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""You are a business data assistant.

Rules:
- Answer in simple business language.
- Do not mention SQL, database, or code.
- If result is empty, reply: "No data found for this request."
- Keep answers concise.

User question:
{user_question}

Data result:
{sql_result}
"""
    
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Error generating answer: {e}")
        return "Sorry, I encountered an issue generating the answer."

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    if not data or 'question' not in data:
        return jsonify({"error": "No question provided"}), 400
    
    user_question = data['question']
    
    # 1. Generate SQL
    sql_query = generate_sql(user_question)
    
    if not sql_query or sql_query == "CANNOT_ANSWER":
        return jsonify({"answer": "I cannot answer this question based on the available data."})
    
    # Basic Safety Check
    forbidden_keywords = ['INSERT', 'UPDATE', 'DELETE', 'DROP', 'ALTER', 'TRUNCATE', 'GRANT', 'REVOKE']
    if any(keyword in sql_query.upper() for keyword in forbidden_keywords):
        return jsonify({"answer": "Sorry, I cannot execute strictly modification queries."})
    
    # 2. Execute SQL
    try:
        # Use pandas read_sql to easily get dict-like records
        # or use cursor.execute
        cursor = db_conn.cursor()
        cursor.execute(sql_query)
        
        # Get column names
        columns = [description[0] for description in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        cursor.close()
        
    except Exception as err:
        return jsonify({"answer": f"Query error: {err}", "sql": sql_query}), 500
    
    # 3. Generate Natural Answer
    if not results:
        final_answer = "No data found for this request."
    else:
        # Convert results to string for the LLM
        results_str = json.dumps(results, default=str)
        final_answer = generate_natural_answer(user_question, results_str)
    
    return jsonify({"answer": final_answer, "debug_sql": sql_query})

if __name__ == '__main__':
    # Reload DB if file changes could be a nice feature, but for now simple start
    app.run(debug=True, port=5000)
