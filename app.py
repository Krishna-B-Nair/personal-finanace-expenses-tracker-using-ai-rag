import sqlite3

def initialize_db():
    conn = sqlite3.connect('finance_tracker.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            amount REAL NOT NULL,
            description TEXT
        )
    ''')
    conn.commit()
    conn.close()

def add_expense():
    # We ask the user for input via the terminal
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (e.g., Food, Rent, Fun): ")
    amount = float(input("Enter amount: "))
    description = input("Short description: ")

    conn = sqlite3.connect('finance_tracker.db')
    cursor = conn.cursor()
    cursor.execute('INSERT INTO expenses (date, category, amount, description) VALUES (?, ?, ?, ?)', 
                   (date, category, amount, description))
    conn.commit()
    conn.close()
    print("Expense saved!")

# This is the "Main Loop"
initialize_db()
while True:
    print("\n--- AI Expense Tracker ---")
    print("1. Add Expense")
    print("2. Exit")
    choice = input("Select an option: ")

    if choice == '1':
        add_expense()
    elif choice == '2':
        break