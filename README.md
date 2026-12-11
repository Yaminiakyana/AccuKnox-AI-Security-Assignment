# AccuKnox AI Security Engineer Assignment

## Overview

Assignment 1 contains three Python programs. The first fetches book data from Open Library and stores it in SQLite. The second reads student scores from a local API, calculates the average, and draws a bar chart. The third imports users from a CSV file into SQLite and skips duplicate emails.

## Technologies Used

- **Python 3.12** for the scripts
- **Requests** for HTTP calls and JSON responses
- **SQLite and `sqlite3`** for storing and querying books and users
- **FastAPI and Uvicorn** for the local scores API
- **pandas and Matplotlib** for calculating the average and plotting scores
- **Python’s `csv` and `re` modules** for reading and validating CSV rows


The scripts create `books.db` and `users.db` in their respective task folders when they run.

## Installation and Setup

From the repository root on macOS or Linux, create a virtual environment and install the dependencies. Use Python 3.12 if you want to match the environment used to check the scores script.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r Assignment-1/requirements.txt
```

## Task 1: Books API and SQLite

### Objective

Fetch book titles, authors, and first publication years from Open Library, save them in SQLite, and display the saved rows.

### Implementation

`fetch_books.py` requests up to ten results for `python programming`. It reads the results from the JSON `docs` list and joins multiple author names for display. Each row is keyed by its Open Library work ID, so seeing the same work again leaves the existing row in place. The script queries SQLite after the insert and prints the rows by title.

### How to Run

From the repository root with the virtual environment active:

```sh
python "Assignment-1/books (Q-1)/fetch_books.py"
```

### Assumptions

The script uses the Open Library work’s first publication year. It skips records without a work ID or title. If an author or year is missing, the database stores `NULL` and the terminal shows `Unknown author` or `Unknown year`.

### Output

The script creates `books.db` with a `books` table. The local database checked for this README held **10 books**. The results can change when Open Library returns a different set of works.

## Task 2: Student Score Analysis

### Objective

Fetch scores over HTTP, calculate the average, and save a chart that shows how each student scored.

### Implementation

`student_api.py` serves five records at `GET /scores`. `analyze_scores.py` reads the response into a pandas DataFrame, calculates the mean of the `score` column, and uses Matplotlib to plot the scores. A dashed line marks the average.

### How to Run

From the repository root, activate the virtual environment in each terminal. In the first terminal, start the API:

```sh
cd "Assignment-1/students(Q-2)"
python -m uvicorn student_api:app --host 127.0.0.1 --port 8000
```

Keep that terminal running. In the second terminal:

```sh
cd "Assignment-1/students(Q-2)"
python analyze_scores.py
```

### Assumptions

The scores are synthetic. A local API supplies the data for this task, with one numeric score per student on a 0–100 scale.

### Output

The current five scores average **82.40/100**. Running the client saves [student_scores.png](<Assignment-1/students(Q-2)/student_scores.png>) in the current folder.

## Task 3: CSV Import into SQLite

### Objective

Read names and emails from a CSV file, save valid rows in SQLite, and keep one record per email.

### Implementation

`import_users.py` uses `csv.DictReader` to read the `name` and `email` columns. It trims whitespace, lowercases emails, and reports the line number of any row it skips. SQLite enforces a unique email constraint. If a later row uses the same email, the original name stays in the database.

### How to Run

From the repository root with the virtual environment active:

```sh
python "Assignment-1/csv_import(Q-3)/import_users.py"
```

### Assumptions

The input is a UTF-8 file named `users.csv` next to the script. Names must be present. Email validation checks basic formatting. Normalized email is the unique identifier for this exercise.

### Output

The script creates `users.db` with a `users` table and prints the number of new users followed by the stored rows. The local database held **four users with four distinct emails**. Rerunning the corrected CSV reported **0 new users**.

## Error Handling and Security

- Both HTTP clients set a timeout and call `raise_for_status()` before parsing JSON.
- Both import scripts bind values to SQL placeholders so values from the API and CSV are treated as data.
- The books table uses a primary key to prevent duplicate work IDs. The users table uses a unique constraint on normalized email addresses.
- The CSV importer checks required headers and skips individual rows with a blank name or invalid email format.
- The score API runs on the loopback address `127.0.0.1` with the run command above. Generated database files are excluded by `.gitignore`.

## Testing and Results

| Check | Result |
| --- | --- |
| Inspect the books database after a live run | The `books` table contained 10 rows. |
| Run the scores client against the local API | It fetched five scores, printed 82.40/100, and generated the chart. |
| Import a CSV row with a blank name and a malformed email | The importer reported the row number and skipped the row. |
| Rerun the corrected CSV with a duplicate email | The importer reported 0 new users. The database held four distinct emails. |

## References

- [Open Library Search API](https://openlibrary.org/dev/docs/api/search)
- [Python SQLite documentation](https://docs.python.org/3/library/sqlite3.html)
- [Python CSV documentation](https://docs.python.org/3/library/csv.html)
- [FastAPI first steps](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [pandas Series.mean](https://pandas.pydata.org/docs/reference/api/pandas.Series.mean.html)
- [Matplotlib savefig](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.savefig.html)
