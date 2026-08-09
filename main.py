import os 
import matplotlib.pyplot as plt
import numpy as np 
import pandas as pd
FILE_NAME = "expenses.csv"
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(
        columns=["date","category","description","amount","type"]
    )
    df.to_csv(FILE_NAME, index=False)
print("Welcome tp Personal Finance Tracker!")

while True:
    print("\n====MENU====")
    print("1. Add Expenses / Income")
    print("2. View All Expenses")
    print("3. View Total Expenses")
    print("4. View Expense Charts")
    print("5. Exit")
    try:
        choice = int(input("please enter your choice:"))
    except ValueError:
        print("invalid choice! Enter a number.")
        continue
    if choice ==1 :
        date = input("Enter expense date (DD/MM/YYYY):")
        category = input("Enter category (Food/Travel/Book/Shopping):")
        description = input("Enter description: ")
        try:
            amount = float(input("Enter amount: "))
        except ValueError:
            print("invalid amount! Please enter a number.")
            continue
        trans_type = input("Enter Type (Expense/Income): ").capitalize()
        if trans_type not in ["Income","Expense"]:
            trans_type = "Expense"
        new_data = pd.DataFrame(
            [
                {
                    "date":date,
                    "category" :category,
                    "description" :description,
                    "amount" : amount,
                    "type" :trans_type,
                }
            ]
        )
        new_data.to_csv(FILE_NAME, mode="a", header=False, index=False)
        print("\nExpense added successfully!")
    elif choice == 2:
        if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
            print("\ntotal expense = 0")
        else:
            df = pd.read_csv(FILE_NAME)
            if df.empty:
                print("No expenses added..")
            else :
                print("\n===== All Expenses =====")
                print(df.to_string(index=False))
    elif choice == 3:
        if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
            print("\ntotal expense = 0")       
        else: 
            df = pd.read_csv(FILE_NAME)
            expense_df = df[df["type"] == "Expense"]

            if expense_df.empty:
                print("\ntotal expense = 0")
            else:
                amounts = expense_df["amount"].to_numpy()
                total = np.sum(amounts)
                print(f"\ntotal expense = {total}")
    elif choice == 4:
        if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:
            print("No data available for charts.")
        else:
            df = pd.read_csv(FILE_NAME)
            expense_df = df[df["type"] == "Expense"]

            if expense_df.empty:
                print("No expense records found to plot.")
            else:
                plt.figure(figsize=(10, 4))

                plt.subplot(1, 2, 1)
                cat_totals = expense_df.groupby("category")["amount"].sum()
                plt.pie(
                    cat_totals, labels=cat_totals.index, autopct="%1.1f%%"
                )
                plt.title("Expense Breakdown")

                plt.subplot(1, 2, 2)
                inc_total = np.sum(df[df["type"] == "Income"]["amount"].values)
                exp_total = np.sum(df[df["type"] == "Expense"]["amount"].values)

                plt.bar(
                    ["Income", "Expense"],
                    [inc_total, exp_total],
                    color=["green", "red"],
                )
                plt.title("Income vs Expense")

                plt.tight_layout()
                plt.show()
    elif choice == 5:
        print("Thank you for using Personal Finance Tracker!")     
        break      
    else:
        print("Invalid choice! Please try again.")

