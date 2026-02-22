import pandas as pd
import os

FILE = "data.csv"

def init_file():
    if not os.path.exists(FILE):
        df = pd.DataFrame(columns=["Type", "Category", "Amount"])
        df.to_csv(FILE, index=False)

def add_transaction(t_type, category, amount):
    df = pd.read_csv(FILE)
    new_entry = {"Type": t_type, "Category": category, "Amount": amount}
    df = df._append(new_entry, ignore_index=True)
    df.to_csv(FILE, index=False)

def get_summary():
    df = pd.read_csv(FILE)
    income = df[df["Type"] == "Income"]["Amount"].sum()
    expense = df[df["Type"] == "Expense"]["Amount"].sum()
    savings = income - expense
    return income, expense, savings