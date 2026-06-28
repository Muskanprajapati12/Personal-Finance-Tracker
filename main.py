# Personal Finance Tracker #
expenses= [] # list of expenses in form of dictionary #
print(" Welcome to Personal Finance Tracker! ")

while True:
    print("====MENU====")
    print(" 1. Add Expenses")
    print(" 2. View All Expenses")
    print(" 3. View Total Expense")
    print(" 4. exit")
    try:
      choice = int(input("please enter your choice:"))
    except ValueError:
        print("invalid choice! Enter a number.")
        continue
    #ADD EXPENSES#

    if(choice ==1):
        date= input("Enter expense date (DD/MM/YYYY):")
        category= input("Enter category (Food/Travel/Books/Shopping):")
        description= input("Enter description:")
        try:
            amount=float(input("Enter amount:"))
        except ValueError:
            print("invalid amount! Please enter a number.")
            continue
        
        expense= {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }
        expenses.append(expense)
        print(" \n Expense added succesfully!")
#  2. VIEW All EXPENSES#
    elif(choice ==2):
        if(len(expenses)==0):
            print("No expenses added..")
        else:
            print("===== All Expenses ======")
            count= 1 
            for expense in expenses:
                print(f"expense number {count}: {expense['date']}, {expense['category']}, {expense['description']}, {expense['amount']} ")
                count= count+1
#  3. VIEW TOTAL SPENDING #
    elif(choice ==3):
        total =0
        for expense in expenses:
            total= total + expense["amount"]
        print("\n total expense = ", total)
        
            
              
#   4. EXIT #
    elif(choice ==4):
        print("Thank you for using Personal Finance Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
