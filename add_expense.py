def add_expense(date, category,amount,description):
    if amount <= 0:
        print("Error:Amount must be positive!")
        return
    conn = sqlite3.connect('finance_tracker.db')
    cursor = conn.cursor()

    cursor.execute('''
                   INSERT INTO expenses(date,category,amount,description)
                   VALUES(?,?,?,?)
                   ''',(date,category,amount,description))
    conn.commit()
    conn.close()
    print(f"Added {amount} for {category}")
