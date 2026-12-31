
print("===== EXPENSE TRACKER =====")

ch = 0
expenses = []

while ch != 5:

    print("\n1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. View Highest Expense")
    print("5. Exit")

    ch = int(input("Enter your choice: "))

    # 1. Add Expense
    if ch == 1:
        name = input("Enter the expense name: ")
        amount = int(input("Enter the amount: "))
        category = input("Enter the category: ")

        expense = {
            "name": name,
            "amount": amount,
            "category": category
        }

        expenses.append(expense)
        print("Expense inserted successfully!")

    # 2. View All Expenses
    elif ch == 2:
        print("\n===== ALL EXPENSES =====")

        if len(expenses) == 0:
            print("No expenses found!")
        else:
            for i in expenses:
                print("Name:", i["name"])
                print("Amount:", i["amount"])
                print("Category:", i["category"])
                print("--------------------")

    # 3. View Total Spending
    elif ch == 3:
        print("\n===== TOTAL SPENDING =====")

        total = 0

        for i in expenses:
            total = total + i["amount"]

        print("Total expense:", total)

    # 4. View Highest Expense
    elif ch == 4:
        print("\n===== HIGHEST EXPENSE =====")

        if len(expenses) == 0:
            print("No expenses found!")
        else:
            highest = 0

            for i in expenses:
                if i["amount"] > highest:
                    highest = i["amount"]

            print("Highest expense:", highest)

    # 5. Exit
    elif ch == 5:
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please try again.")
