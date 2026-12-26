# AccuKnox Assignment

This repo has three small Python tasks and my written answers.

## Setup

You need Python 3. These commands are for Windows PowerShell.

```powershell
git clone https://github.com/TheSangamX/accuknox-assignment.git
cd accuknox-assignment
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## How to run

Run every command from the main folder.

### Books API to SQLite

```powershell
python ps1_books_api/books.py
```

### CSV users to SQLite

```powershell
python ps1_csv_to_sqlite/import_users.py
```

### Student scores and chart

Start the mock API and keep it running:

```powershell
python -m uvicorn mock_api:app --app-dir ps1_student_scores
```

Open a second terminal, activate `.venv` again, and run:

```powershell
python ps1_student_scores/scores.py
```

It prints the average and saves `chart.png` in the `ps1_student_scores` folder.

## Assumptions

- Two books are the same only if both the title and the author match. The books API gives mock data that can change, so the list can grow after each run.
- In the CSV task, each user is identified by email, and capital letters do not matter. If an email comes twice, I keep the first name. Rows with no name or a wrong email are skipped and counted.
- No API was given for student scores, so I made a small local one with sample data.

## Security notes

- Values go into SQL queries through `?`, which protects against SQL injection.
- API calls stop after 10 seconds if the server does not reply.
- The email check only looks at the format, so a fake email in the right format will pass.
- `.gitignore` keeps the database files and `.venv` out of GitHub.
- The names and emails in the CSV are made up.

## Links

- Q4 Python: [pipeline.py](https://github.com/TheSangamX/Multi-Agent-AI-Research-System/blob/main/pipeline.py) (built with AI help)
- Q5 Database: [18_customer_report.sql](https://github.com/TheSangamX/mysql-basics/blob/main/18_customer_report.sql) (written by AI, I use it for practice)
- [Assignment 2](assignment2.md)
- [Assignment 3](assignment3.md)

## AI usage

AI explained the steps of the three coding tasks and wrote most of the code. I ran it and checked the output.

For the written answers, AI made the draft from my projects and my notes, and I checked and edited it.

I also took AI help in neo-rag and in the research system. The SQL files in mysql-basics were written by AI.