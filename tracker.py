import datetime
import json
import os

FILE_NAME = "expenses.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_expense():
    amount = float(input("Enter amount: ₹"))
    category = input("Enter category (Food, Travel, etc): ")
    note = input("Note: ")
    
    expense = {
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "amount": amount,
        "category": category,
        "note": note
    }
    
    data = load_data()
    data.append(expense)
    save_data(data)
    print("Expense added successfully!\n")

def view_expenses():
    data = load_data()
    if not data:
        print("No expenses yet.\n")
        return
    
    total = sum(item['amount'] for item in data)
    print(f"\n--- All Expenses ---")
    for item in data:
        print(f"{item['date']} | ₹{item['amount']} | {item['category']} | {item['note']}")
    print(f"--- Total: ₹{total} ---\n")

def main():
    while True:
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        choice = input("Enter your choice: ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")

if __name__ == "__main__":
    main()
