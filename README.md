# Gemini SQL Assistant

A Streamlit application that converts natural-language questions into SQLite queries and displays matching employee records.

## Features

- Gemini-powered text-to-SQL generation
- SQLite query execution
- Count-query support with optional matching-row results
- Streamlit tables and metrics
- Basic SQL error handling

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```env
API_KEY=your_google_gemini_api_key
```

Initialize the database and run the app:

```bash
python sql.py
streamlit run app.py
```

Open the local URL displayed by Streamlit.

## Project Files

- `app.py` - Streamlit interface
- `sql.py` - creates the sample SQLite database
- `sql_test.py` - prints sample query results
- `ex1.py` - additional example script
