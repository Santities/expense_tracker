# EXPENSE TRACKER
This project is a personal expense tracker that helps users record, organize, and 
analyze their daily spending from the command line. It saves every purchase to a 
local JSON file, making sure your financial history is never lost when you close 
the program. Users can log items with validated dates, amounts, and payment methods,
then view itemized lists or generate spending reports by category. The program also
calculates total and average expenses while sharing a helpful financial tip every 
time it runs. It is built for students, every day budgeters, and cash or e-wallet 
users who want a simple, private way to manage their money offline.

## Features: 
- Add expenses with item, category, amount, date, and mode of payment
- You can add more expenses, view your expenses, see your total spent, report the total for category or payment mode, and find the average amount.
- Saves your expenses in a JSON. You can load your previous expenses whenever you want
- Gives you daily financial tips 

## How to run:
- Input the right choice option: add, view, total, report, average, or quit
- Once you choose add input the correct item, category, amount, date, and mode of payment
- If you do not add an expense and choose: view, total, report, and average, you will get no result.
- go to main.py and run the code.
 
## How to test: 
- Go to test_project.py, input sample expenses, and get the function you want to test.
- Make sure the function you are testing and the sample expenses correspond to each other, if not, it will not work
- REMEMBER TO ASSERT A RESULT
- pip install -r requirements.txt and then pytest

# What is inside the files? 
## Project.py
- This has all of your functions that make the main code work and look organized. 
- It makes the menu work and gets rid of all the errors that may occur. 
- This is the "skeleton" of the code, how your body functions and works.
- If you want to test, you have to get from this Python file and import whatever function you want to test

## test_project.py
- This is the testing of your functions to see if they work or not
- Without this, we can never know if our functions do their job, leading to a collapsed code
- These are your "muscles" that can be repaired if ever it gets damaged

## main.py
- Of course, this is your main code with the menu, tip of the day, JSON files, etc.
- It has all the menu choices and if/elif/else statements that make the menu choices do something
- This is the "skin" part of the code, meaning what you see outside.

# Design Notes:
## Why JSON?
JSON looks more organized when saving expenses, especially when used with indention.
Once you look at the JSON file, it is very readable, which is what everyone wants.

## What is the format for the date?
The format when inputting the date you purchased your item is: YYYY-MM-DD, with 0 if your month is a 1-digit month
Why? it is a clean and professional way of inputting dates. You must input a 0 so that it is a consistent 2-digit every time
even if you input a 2-digit month.

If you try to input the wrong date, you cant. There is a pattern checker: it checks that specific patter
of year coming first, followed by the month that requires the 0 in a single digit month, then the day.
