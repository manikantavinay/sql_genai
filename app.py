import re
import streamlit as st
import sqlite3
from dotenv import load_dotenv
import os
import pandas as pd


from google import genai

load_dotenv()

DB_FILE = "Naresh_it_employee1.db"
TABLE_NAME = "Naresh_it_employee"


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
def get_default_sql(question: str) -> str | None:
    text = question.strip().lower()
    if not text:
        return None

    show_patterns = [
        "show the table",
        "show table",
        "show all",
        "display table",
        "display all",
        "view table",
        "view all",
        "list all",
        "all records",
        "all rows",
        "show data",
        "show records",
    ]
    if any(pattern in text for pattern in show_patterns):
        return f"select * from {TABLE_NAME}"

    return None


def get_table_query_for_count(sql_query_text: str) -> str | None:
    count_sql = sql_query_text.strip()
    if not count_sql.lower().startswith("select count("):
        return None

    match = re.search(r"from\s+.+", count_sql, re.I)
    if not match:
        return None

    from_clause = match.group(0)
    return f"select * {from_clause}"

prompt = [
    """
    You are an expert in converting English questions to SQL queries.
    The SQL database table is named Naresh_it_employee and the columns are:
    employee_name, employee_role, employee_salary.

    Example 1: "how many entries of records are present?"
    Output SQL: select count(*) from Naresh_it_employee

    Example 2: "tell me all the employees working in data science"
    Output SQL: select * from Naresh_it_employee where employee_role = 'data science'

    Example 3: "show the table"
    Output SQL: select * from Naresh_it_employee

    Important:
    - Do not include backticks, SQL keywords like "sql" in the response, or any leading/trailing semicolons.
    - If the user asks to show the table, always return a SELECT * query.
    - Return only the SQL query text.
    """
]
st.set_page_config(page_title="I can Rtrieve Any query")
st.header("Gemini App To retrieve SQL Data")
question = st.text_input("Input: ", key="input")
show_matching_rows = st.checkbox("Show matching rows for count queries", value=True)
submit = st.button("Ask the question")

if submit:
    if not API_KEY:
        st.error("API_KEY is missing. Add it to the .env file and rerun the app.")
    elif not question.strip():
        st.warning("Enter a question before submitting.")
    else:
        sql_query_text = get_default_sql(question)
        if sql_query_text is None:
            sql_query_text = get_gemini_response(question, prompt)
        print(sql_query_text)

        st.subheader("Generated SQL Query")
        st.code(sql_query_text, language="sql")

        try:
            rows, columns = sql_query(sql_query_text, DB_FILE)
        except sqlite3.Error as err:
            st.error(f"SQL error: {err}")
        else:
            st.subheader("The Response is")
            if rows:
                if columns and len(rows) == 1 and len(columns) == 1 and sql_query_text.strip().lower().startswith("select count("):
                    st.metric(columns[0], rows[0][0])
                    st.write("This query returned a single scalar value.")
                    if show_matching_rows:
                        detail_sql = get_table_query_for_count(sql_query_text)
                        if detail_sql:
                            detail_rows, detail_columns = sql_query(detail_sql, DB_FILE)
                            if detail_rows and detail_columns:
                                st.subheader("Matching rows")
                                st.metric("Matching rows", len(detail_rows))
                                st.dataframe(pd.DataFrame(detail_rows, columns=detail_columns), use_container_width=True)
                elif columns:
                    st.metric("Rows returned", len(rows))
                    st.dataframe(pd.DataFrame(rows, columns=columns), use_container_width=True)
                else:
                    st.write(rows)
            else:
                st.info("No rows returned for this query.")
