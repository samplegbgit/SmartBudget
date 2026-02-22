import pandas as pd
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

FILE = "data.csv"

def show_expense_chart():
    df = pd.read_csv(FILE)
    expenses = df[df["Type"] == "Expense"]
    category_sum = expenses.groupby("Category")["Amount"].sum()

    category_sum.plot(kind="bar")
    plt.title("Expense by Category")
    plt.show()

def generate_report(income, expense, savings):
    doc = SimpleDocTemplate("reports/financial_report.pdf")
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(f"Total Income: ₹{income}", styles["Normal"]))
    elements.append(Paragraph(f"Total Expense: ₹{expense}", styles["Normal"]))
    elements.append(Paragraph(f"Total Savings: ₹{savings}", styles["Normal"]))

    doc.build(elements)