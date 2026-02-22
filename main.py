from budget_manager import init_file, add_transaction, get_summary
from analytics import show_expense_chart, generate_report
import os

if not os.path.exists("reports"):
    os.makedirs("reports")

init_file()

print("SMART BUDGET TRACKER ")

while True:
    print("\n1. Add Income")
    print("2. Add Expense")
    print("3. View Summary")
    print("4. Show Expense Chart")
    print("5. Generate Report")
    print("6. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        amount = float(input("Enter income amount: "))
        add_transaction("Income", "General", amount)

    elif choice == "2":
        category = input("Enter expense category (Food/Rent/Travel/etc): ")
        amount = float(input("Enter expense amount: "))
        add_transaction("Expense", category, amount)

    elif choice == "3":
        income, expense, savings = get_summary()
        print(f"\nIncome: ₹{income}")
        print(f"Expense: ₹{expense}")
        print(f"Savings: ₹{savings}")

    elif choice == "4":
        show_expense_chart()

    elif choice == "5":
        income, expense, savings = get_summary()
        generate_report(income, expense, savings)
        print("Report Generated!")

    elif choice == "6":
        break