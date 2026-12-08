# THE FUNCTIONS

import re
import json

def get_amount():
    while True:
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("ERROR: Please enter a numeric value")
        else:
            if amount <= 0:
                print("ERROR: Enter a valid amount")
            else:
                return amount


def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses added")
    else:
        print(f"{'#':<4}{'Item':<20}{'Category':<17}{'Amount':<15}{'Date':<13}{'Payment':<9}") #HEADER
        for i in range(len(expenses)):
            expense = expenses[i]

            print(
                f"{i + 1:<4}"
                f"{expense['Item']:<20}"
                f"{expense['Category']:<17}"
                f"{expense['Amount']:<15}"
                f"{expense['Date']:<13}"
                f"{expense['Payment']:<9}"
                ) #THIS IS PRINTING THE ROWS USING THE SAME COLUMN WIDTHS


def get_total(expenses):
    if len(expenses) == 0:
        return 0
    else:
        total = 0
        for expense in expenses:
            total = total + expense["Amount"]  # INSIDE the loop
        return total

def ask_report(expenses):
    if len(expenses) == 0:
        return "No expenses added!"
    else:
        report_type = input("Category or Payment? ").strip().capitalize()


def get_report(expenses, report_type):
        if report_type not in ["Category", "Payment"]:
            return "ERROR, please enter a valid report type"
        else:
            totals = {}
            for expense in expenses:
                group = expense[report_type]

                if group in totals:
                    totals[group] = totals[group] + expense["Amount"]
                else:
                    totals[group] = expense["Amount"]

            for category in totals:
                print(category, totals[category], sep=": ")

            return totals

def get_payment():
    mode_payments = ["Cash", "Card", "E-wallet"]

    while True:
        pay = input("Mode of payment(Cash, Card, E-wallet): ").strip().capitalize()
        if pay in mode_payments:
            return pay
        else:
            print("ERROR: Enter a valid payment")


def is_valid_date(text):
    return (
        re.search(r"^(\d{4})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$", text) is not None
    )


def get_date():
    while True:
        date = input("Date purchased: ").strip()
        if is_valid_date(date):
            return date
        else:
            print("ERROR: Enter a valid date")


# OPEN AND SAVING THE EXPENSES:

FILENAME = "expenses.json"

def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        json.dump(expenses, file, indent=2)


def load_expenses():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
