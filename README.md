
# Gemini SQL Agent

A Natural Language SQL Agent built using LangChain, Google Gemini, Streamlit, and SQLite.

This project allows users to interact with a SQL database using natural language questions instead of writing SQL queries manually.

## Features

- Ask database questions using natural language.
- Google Gemini integration.
- LangChain SQL Agent.
- Automatic SQL query generation.
- SQL query checking and execution.
- SQLite database integration.
- Interactive Streamlit chat interface.
- Chat history support.

## Tech Stack

- Python
- LangChain
- Google Gemini
- Streamlit
- SQLite
- SQLAlchemy

## Project Structure

```text
Gemini-SQL-Agent/
│
├── app.py
├── Chinook.db
├── requirements.txt
├── README.md
├── .gitignore
└── Building_SQL_Agent_using_Langchain.ipynb
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd Gemini-SQL-Agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## Gemini API Key

The application requires a Google Gemini API key.

You can obtain an API key from Google AI Studio:

https://aistudio.google.com/

Enter your API key in the application's password field when prompted.

Never upload your API key to GitHub.

## Database

This project uses the Chinook SQLite sample database.

The database contains music-related information such as artists, albums, tracks, customers, and invoices.

## Example Questions

- How many tracks are in the database?
- Which are the top 5 artists with the highest number of albums?
- Show the names of all customers.
- Which genre has the highest number of tracks?

## Project Status

Completed - Gemini-powered SQL Agent with an interactive Streamlit interface.
