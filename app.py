import streamlit as st
import sqlite3
from dotenv import load_dotenv
import os
import pandas as pd
from google import genai

load_dotenv()

API_KEY = os.getenv("API_KEY")
client = genai.Client(api_key=API_KEY) if API_KEY else None


def get_gemini_response(question, prompt):
    if client is None:
        raise ValueError("API_KEY is missing. Add it to the .env file before using the app.")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[question, prompt],
    )
    return response.text


def sql_query(query, db):
    connection = sqlite3.connect(db)
    cursor = connection.cursor()
    cursor.execute(query)
    columns = [column[0] for column in cursor.description]
    rows = cursor.fetchall()
    connection.commit()
    connection.close()

    for row in rows:
        print(row)

    return rows, columns
prompt = [
    """
    You are an expert in converting English questions to SQL queries.
    The SQL database table is named Naresh_it_employee and the columns are:
    employee_name, employee_role, employee_salary.

    Example 1: "how many entries of records are present?"
    Output SQL: select count(*) from Naresh_it_employee

    Example 2: "tell me all the employees working in data science"
    Output SQL: select * from Naresh_it_employee where employee_role = 'data science'

    Important:
    - Do not include backticks, SQL keywords like "sql" in the response, or any leading/trailing semicolons.
    - Return only the SQL query text.
    """
]
st.set_page_config(page_title="I can Rtrieve Any query")
st.header("Gemini App To retrieve SQL Data")
question=st.text_input("Input: ",key="input")
submit = st.button("Ask the question")

if submit:
    if not API_KEY:
        st.error("API_KEY is missing. Add it to the .env file and rerun the app.")
    else:
        sql_query_text = get_gemini_response(question, prompt)
        print(sql_query_text)

        st.subheader("Generated SQL Query")
        st.code(sql_query_text, language="sql")

        rows, columns = sql_query(sql_query_text, "Naresh_it_employee1.db")
        st.subheader("The Response is")

        if rows:
            st.metric("Rows returned", len(rows))
            st.dataframe(pd.DataFrame(rows, columns=columns), use_container_width=True)
        else:
            st.info("No rows returned for this query.")
