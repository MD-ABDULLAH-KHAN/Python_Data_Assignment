
# Python Data Assignment

This repository contains three Python programs demonstrating data fetching, data analysis, CSV file handling, database operations and data visualization.

## Technologies Used

- Python 3.12
- Requests
- CSV
- SQLite3
- Matplotlib
- uv

## Project Structure

```text
Python_Data_Assignment/
│
├── src/
│   └── python_data_assignment/
│       │
│       ├── problem_1_books_api/
│       │   ├── main.py
│       │   └── books.db
│       │
│       ├── problem_2_student_scores/
│       │   ├── main.py
│       │   └── student_scores.png
│       │
│       └── problem_3_csv_database/
│           ├── main.py
│           ├── users.csv
│           └── users.db
│
├── .gitignore
├── pyproject.toml
└── uv.lock
```

## Problem 1: Book Data from Open Library

In this problem, I used the Open Library API to fetch information about books.

The program:
- Fetches book details using the Requests library.
- Extracts book titles, authors and publication years.
- Stores the information in an SQLite database.
- Displays the stored book records.

## Problem 2: Student Performance Analysis

In this problem, I used an online student performance CSV dataset.

The program:
- Downloads student data using the Requests library.
- Reads student records using the CSV module.
- Extracts mathematics scores of the first 10 students.
- Calculates the average mathematics score.
- Creates a bar chart using Matplotlib.
- Displays and saves the chart.

## Problem 3: CSV File Handling and SQLite Database

In this problem, I created a CSV file containing user information and stored the records in an SQLite database.

The program:
- Reads user details from a CSV file.
- Creates a users table in SQLite.
- Inserts the CSV records into the database.
- Retrieves and displays all stored records.

## Installation and Setup

1. Clone this repository:

```bash
git clone https://github.com/MD-ABDULLAH-KHAN/Python_Data_Assignment.git
```

2. Open the project folder:

```bash
cd Python_Data_Assignment
```

3. Install the required libraries:

```bash
uv sync
```

4. Run any problem using:

```bash
uv run python src/python_data_assignment/problem_1_books_api/main.py
```

```bash
uv run python src/python_data_assignment/problem_2_student_scores/main.py
```

```bash
uv run python src/python_data_assignment/problem_3_csv_database/main.py
```

## Author

**MD ABDULLAH KHAN**

- Course: B.Tech
- Branch: Artificial Intelligence and Data Science (AIDS)
- Section: B2
- GitHub: [MD-ABDULLAH-KHAN](https://github.com/MD-ABDULLAH-KHAN)
