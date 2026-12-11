# AccuKnox AI-Security-Assignment

Three small programs for practicing HTTP, SQLite, and data analysis. Each program has a command-line entry point and separates the core steps into functions so you can try rewriting one piece at a time.

## Setup

Open a terminal in this folder. The examples were checked with Python 3.12.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## 1. Open Library search and SQLite

Start with the offline sample. Its books and work IDs are made up for practice.

```sh
python books/fetch_books.py --fixture books/sample_search.json --db practice_books.db
```

Use the live service once you are ready to test the HTTP step:

```sh
python books/fetch_books.py "python programming" --limit 10
```

The live command writes to `books.db` by default. The script prints all previously saved books in that database, including any from earlier searches.

1. **`fetch_search`** sends a GET request. Requests encodes the values in `params` into the URL. The timeout limits how long the program waits for a stalled connection or read. `raise_for_status()` checks the HTTP response before `json()` converts the body to Python objects.
2. **`extract_books`** looks inside the top-level `docs` list. For each usable result, it creates a tuple in the order the SQL expects. `author_name` is a list, so the program joins multiple names. Missing authors and years become Python `None`, which SQLite stores as `NULL`. A document without a work key or title is skipped. `first_publish_year` refers to the work's first publication.
3. **`save_and_read`** uses the Open Library work key as the primary key. Two different works can have identical titles. `ON CONFLICT` updates the row for a work that has already been saved. The question marks bind data values separately from the SQL. The inner connection context commits the writes together or rolls them back on error. The outer context closes the connection.
4. The final `SELECT` reads persisted records back from SQLite. The print loop adds readable labels for missing values.

**Write your own version.** Start by printing the raw `docs` from the fixture. Next produce one tuple for the first book, then handle every document. Create the table and insert one tuple before using `executemany`. Run the import twice and check that the count stays at three. Change the title of a fixture book while keeping its key, then check which value SQLite displays.

[Open Library Search API](https://openlibrary.org/dev/docs/api/search) · [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html)

## 2. Student scores from a local API

The sample assumes one score per record on a 0–100 scale. FastAPI serves five example records because there is no external student scores API in this exercise.

With the virtual environment active, start the server in one terminal:

```sh
python -m uvicorn student_api:app --app-dir students --host 127.0.0.1 --port 8000
```

From the project folder in another terminal with the same virtual environment active:

```sh
python students/analyze_scores.py
```

The example scores average **82.00/100**. The command writes `student_scores.png` to the current folder. A sample chart is included in the `students` folder.

- **`student_api.py`** maps an HTTP GET at `/scores` to a function that returns a list of dictionaries. FastAPI serializes the list as JSON.
- **`fetch_scores`** checks the response status, parses JSON, and makes sure there is at least one record. It rejects blank names and scores outside the allowed range. Pandas builds a DataFrame from the validated records.
- **`main`** calculates the mean of the score column. **`save_chart`** draws the scores as bars and the mean as a dashed line. Using integer bar positions gives each record its own bar, even when two students share a name.

**Write your own version.** Inspect the JSON at `http://127.0.0.1:8000/scores` before writing the client. Calculate the mean by hand, then with pandas. Change Kiran's score from 68 to 78, restart the server, and check that the mean increases to 84. Try an empty list and a score of 101 to see where validation fails.

## 3. CSV import into SQLite

```sh
python csv_import/import_users.py
```

The default input is `csv_import/users.csv`. The output database is `users.db` in the current folder. You can pass a different CSV path and use `--db` to isolate each experiment.

- **`read_users`** checks the headers and reads each row by column name. It trims whitespace and lowercases email addresses as a matching rule for this practice dataset. Its email pattern catches common formatting errors. It reports invalid rows and continues.
- **`import_and_read`** creates the table and inserts valid records using SQL parameters. SQLite enforces uniqueness on the normalized email. The first name saved for an email stays in the database when a later row conflicts. The program reads the stored rows back for display.

**Write your own version.** Print the valid name–email pairs before adding any SQL. Then import the sample twice. Expect three inserts on the first run and three duplicates on the second. Try a fourth person with a name like `O'Neil`, a duplicate email in uppercase, and a row with no `@`.

## Verification in this workspace

The books program was checked with the offline fixture and a live Open Library search. The fixture run was repeated to verify that it kept the same three rows. The scores client fetched all five records over HTTP from the local FastAPI server and generated the chart with a mean of 82.00. The CSV importer was run twice against the provided data and checked with separate invalid and duplicate rows.
