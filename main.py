import random
import statistics
from project import get_date
from project import get_payment
from project import show_expenses
from project import get_amount
from project import get_total
from project import save_expenses
from project import load_expenses
from project import get_report


def main():
    tips = [
        "Record every single expense to track where your money goes.",
        "Keep all your receipts for better budget management.",
        "Set aside a small percentage of your income for emergency savings.",
        "Distinguish between your absolute needs and temporary wants.",
    ]

    expenses = load_expenses()
    daily_tip = random.choice(tips)
    print("Tip of the day:", daily_tip)

    while True:

        choice = input("Menu: add, view, total, report, average, quit: ").strip().lower()

        if choice == "add":
            item = input("Item: ").strip().title()
            category = input("Category: ").strip().title()
            amount = get_amount()
            date = get_date()
            payment = get_payment()
            expense = {
                "Item": item,
                "Category": category,
                "Amount": amount,
                "Date": date,
                "Payment": payment,
            }
            expenses.append(expense)
            save_expenses(expenses)
            print("Expenses added!")

        elif choice == "view":
            show_expenses(expenses)

        elif choice == "total":
            result = get_total(expenses)
            print("Total spent:", result)

        elif choice == "report":
            get_report(expenses, "Category or Payment")

        elif choice == "average":
            if len(expenses) == 0:
                print("No expenses added!")
            else:
                amounts = []
                for expense in expenses:
                    amounts.append(expense["Amount"])
                print("Average expenses:", round(statistics.mean(amounts), 2))

        elif choice == "quit":
            print("Thank you and Goodbye!")
            break

        else:
            print("Input a valid menu option")


if __name__ == "__main__":
    main()
