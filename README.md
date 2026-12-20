# Gemini SQL Assistant

A Streamlit application that converts natural-language questions into SQLite queries using Google Gemini and displays the matching employee records.

## Features

- Gemini-powered natural-language-to-SQL generation
- SQLite query execution
- Count queries with optional matching-row results
- Streamlit metrics and tables
- Basic SQLite error handling
- Automatic handling for common table-display questions
- Environment-variable configuration through `.env`

## Tech Stack

- Python
- Streamlit
- Google Gen AI SDK
- SQLite
- pandas
- python-dotenv

## Project Structure

```text
sql_genai/
├── app.py                  # Streamlit interface and Gemini integration
├── sql.py                  # Creates and populates the SQLite database
├── sql_test.py             # Prints sample query results
├── ex1.py                  # Additional example script
├── requirements.txt        # Python dependencies
└── readme.txt              # Short project notes
```

## Database Schema

The application uses `Naresh_it_employee1.db` and the `Naresh_it_employee` table:

| Column | Type |
| --- | --- |
| employee_name | VARCHAR(20) |
| employee_role | VARCHAR(30) |
| employee_salary | FLOAT |

## Prerequisites

- Python 3.9 or newer
- A Google Gemini API key
- Internet access for Gemini API requests

## Installation

Clone the repository:

```bash
git clone https://github.com/manikantavinay/sql_genai.git
cd sql_genai
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows, activate it with:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Create a `.env` file in the project root:

```env
API_KEY=your_google_gemini_api_key
```

Do not commit the `.env` file or API key to Git.

## Initialize the Database

```bash
python sql.py
```

This creates `Naresh_it_employee1.db` and inserts the sample employee records.

## Run the App

```bash
streamlit run app.py
```

Open the local URL displayed by Streamlit, typically:

```text
http://localhost:8501
```

## Usage

1. Enter a natural-language question.
2. Submit the question.
3. Review the generated SQL query.
4. View the query result as a metric or Streamlit table.

Example questions:

- `How many employee records are present?`
- `Tell me all employees working in data science.`
- `Show the table.`
- `Show employees with a salary greater than 80000.`
- `Display all software engineers.`

For count queries, use the **Show matching rows** checkbox to display the underlying matching records.

## How It Works

1. The app receives a natural-language question.
2. It handles common table-display questions with a direct SQLite query.
3. Other questions are sent to Gemini with a schema-aware prompt.
4. Gemini returns a SQL query.
5. The app executes the query against the SQLite database.
6. Query results are shown as metrics or tables.

## Security Notes

The current prototype executes SQL returned by the language model. Before exposing this app beyond a local demo, it should validate that queries are read-only and reject SQL outside a strict allowlist.

Recommended safeguards include:

- Permit only `SELECT` statements
- Reject semicolons and multiple statements
- Reject destructive keywords and database-system tables
- Validate tables and columns against an explicit schema
- Use a read-only SQLite connection
- Set low API and database timeouts
- Add tests for prompt and SQL validation

## Limitations

- Uses a fixed database and schema
- Gemini output is not guaranteed to be valid SQL
- The SQLite database is created with a separate setup script
- The app has limited automated test coverage
- It is intended as a prototype rather than a production query service

## Possible Improvements

- Add SQL validation and read-only database access
- Dynamically inspect the database schema
- Support multiple tables and databases
- Add query history and CSV export
- Retry invalid SQL with Gemini error feedback
- Add API usage limits and timeouts
- Improve the interface and loading states
- Add automated tests and CI checks
- Deploy with Docker and environment-based secrets management

## License

No license is currently specified. Add a license before using this project for public distribution or reuse.
