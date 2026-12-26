# AccuKnox Assignment

This repo has three small Python tasks and the written answers.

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

Run every command from the main folder. I ran the three Python tasks and checked the output.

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

### SQL report (Q5)

This file is for MySQL and needs the `shop_db` database. In MySQL Workbench, first run `01_create_tables.sql` and `02_insert_data.sql` from [mysql-basics](https://github.com/TheSangamX/mysql-basics), then run `q5_sql/customer_report.sql`.

## Assumptions

- I treat two books as the same only if both title and author match. The books API gives mock data that can change, so you may see more than 5 books after a few runs.
- In the CSV, one email means one user, and capital letters do not matter. If an email comes twice, the first name stays. Rows with no name or a wrong email are skipped and counted.
- No API was given for the student scores, so the task uses a small local one with sample data.

## Security notes

- Values go into SQL queries through `?`, which protects against SQL injection.
- API calls stop after 10 seconds if the server does not reply.
- The email check looks only at the format. A fake email in the right format will still pass.
- `.gitignore` keeps the database files and `.venv` out of GitHub.
- The names and emails in the CSV are made up.

## Links

- Q4 Python: [pipeline.py](https://github.com/TheSangamX/Multi-Agent-AI-Research-System/blob/main/pipeline.py)
- Q5 Database: [customer_report.sql](q5_sql/customer_report.sql)
- [Assignment 2](assignment2.md)
- [Assignment 3](assignment3.md)