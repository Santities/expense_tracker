from expense_tracker.project import get_report
from expense_tracker.project import is_valid_date
from expense_tracker.project import get_total

def test_calculate_totals_category():
    sample_expenses = [
        {"Item": "Lunch", "Category": "Food", "Amount": 100.0, "Payment": "Cash"},
        {"Item": "Dinner", "Category": "Food", "Amount": 250.0, "Payment": "Card"},
        {"Item": "Bus", "Category": "Transport", "Amount": 50.0, "Payment": "Cash"},
    ]
    result = get_report(sample_expenses, "Category")
    assert result == {"Food": 350.0, "Transport": 50.0}


def test_calculate_totals_payment():
    sample_expenses = [
        {"Item": "Lunch", "Category": "Food", "Amount": 100.0, "Payment": "Cash"},
        {"Item": "Dinner", "Category": "Food", "Amount": 250.0, "Payment": "Card"},
        {"Item": "Bus", "Category": "Transport", "Amount": 50.0, "Payment": "Cash"},
    ]

    result = get_report(sample_expenses, "Payment")
    assert result == {"Cash": 150.0, "Card": 250.0}

def test_date():
    #Good dates(should return true)
    assert is_valid_date("2026-11-10") == True
    assert is_valid_date("2025-09-25") == True

    #Bad dates(should return false)
    assert is_valid_date("2026-13-01") == False  # Invalid month (13)
    assert is_valid_date("2026-06-35") == False  # Invalid day (35)
    assert is_valid_date("11-10-2026") == False  # Wrong format (YYYY-MM-DD)
    assert is_valid_date("hello") == False #Not a date

def test_get_total():
    sample_expenses = [
        {"Item": "Lunch", "Amount": 100.0, "Payment": "Cash"},
        {"Item": "Dinner", "Amount": 250.0, "Payment": "Card"},
        {"Item": "Bus", "Amount": 50.5, "Payment": "Cash"},
    ]

    assert get_total(sample_expenses) == 400.5
    assert get_total([]) == 0