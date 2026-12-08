# EXPENSE TRACKER
A command-line expense tracker written in Python. It lets you record what you spend, view your expenses in a table, and 
get totals, averages, and reports. Your expenses are saved to a local file, so they are still there the next time you 
run the program.

I built this while learning Python with Harvard's CS50P course.

## Features: 
- Add an expense with an item, category, amount, date, and payment method
- View all expenses in an aligned table
- See your total spending and your average expense
- Get a report of totals grouped by category or by payment method
- Saves expenses to expenses.json and loads them when the program starts
- Shows a random money tip each time it starts
- Rejects bad input: amounts that are not positive numbers, dates in the wrong format, and unknown payment methods

## Requirements:
- Python 3
- pytest (only if you want to run tests on the code)

## How to run:
Open a terminal inside main.py and run:

    python main.py
Run it from inside the project folder so that expenses.json is saved in the right place.

The menu options are:

| Option | What it does |
| :--- | :--- |
| `add` | Add a new expense |
| `view` | Show all expenses in a table |
| `total` | Show the total amount spent |
| `report` | Show totals by category or by payment method |
| `average` | Show the average expense |
| `quit` | Save and exit |

## Rules for entering Data:
1. Amount: a number greater than 0
2. Date: YYYY-MM-DD, with two digits for the month and day, for example 2026-11-10
3. Payment method: Cash, Card, or E-wallet (capital letters do not matter)
 
## How to test: 
        pip install -r requirements.txt
        pytest
The tests are in test_project.py. They cover the total calculation, the category and payment reports, and date validation.

## Project files

| File | What is contains |
| :--- | :--- |
| `main.py` | The menu that you interact with |
| `project.py` | The functions: checking input, saving and loading, totals, and reports |
| `test_project.py` | The pytest tests for the functions |
| `requirements.txt` | The extra libraries needed to run the tests |
| `expenses.json` | Created when you add your first expense. It stays on your computer and is not uploaded to GitHub (it is listed in `.gitignore`). |



# Design Notes
**Why JSON?** It is plain text that a person can read, and Python's built-in json library can save a list of expenses in one step.

**Why must dates use two digits?** Requiring _2026-01-05_ instead of _2026-1-5_ keeps every date in the same shape. A regular expression checks the format, and the dates also sort correctly as text.

**Known limits:**

- The date check only looks at the shape of the date. A date like 2026-02-31 is accepted even though it does not exist.
- Expenses are saved as plain text with no encryption, so do not store sensitive details.
- If expenses.json is deleted or damaged, the program starts with an empty list, and the next save replaces the file.
- There is no way yet to edit or delete an expense.

## Ideas for the future
- Edit and delete expenses
- Filter expenses by date
- A web version of the tracker