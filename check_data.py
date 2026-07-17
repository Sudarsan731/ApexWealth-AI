import sqlite3

def view_seeded_data():
    connection = sqlite3.connect("apexwealth.db")
    cursor = connection.cursor()
    
    print("--- Fetching User Data ---")
    cursor.execute("SELECT * FROM users;")
    users = cursor.fetchall()
    for user in users:
        print(f"User ID: {user[0]} | Username: {user[1]} | Email: {user[3]}")
    
    print("\n--- Fetching Expenses Attached to User ---")
    # Using your exact schema: expenses table and expense_id column
    cursor.execute("""
        SELECT expenses.expense_id, users.username, expenses.amount, expenses.raw_discription, expenses.ai_predicted_category
        FROM expenses
        JOIN users ON expenses.user_id = users.user_id;
    """)
    expenses = cursor.fetchall()
    for exp in expenses:
        print(f"ID: {exp[0]} | Owner: {exp[1]} | Amount: ${exp[2]} | Desc: '{exp[3]}' | AI Tag: {exp[4]}")
        
    connection.close()

if __name__ == "__main__":
    view_seeded_data()