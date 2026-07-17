import sqlite3
def setup_database():
    connection=sqlite3.connect("apexwealth.db")
    cursor=connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    print("Test data for the apex wealth AI")
    try:
        cursor.execute("INSERT OR IGNORE INTO users(username,password,email) VALUES(?,?,?)",
                        ("Sudarsan", "hashed_secure_password_123", "sudarsan@email.com"))
        cursor.execute("SELECT user_id FROM users WHERE username = 'Sudarsan';")
        user_id = cursor.fetchone()[0]
        mock_expenses = [
            (user_id, 150.50, 'Got chicken biryani at midnight', 'Food', 0.94),
            (user_id, 45.00, 'Uber ride to Chennai Central', 'Transport', 0.97),
            (user_id, 1200.00, 'Paid monthly room rent', 'Utilities', 0.99),
            (user_id, 85.00, 'Bought a mechanical arm gripper component', 'Entertainment', 0.88)]
        cursor.executemany("""
        INSERT OR IGNORE INTO expenses(user_id, amount, raw_discription , ai_predicted_category, ai_confidence_score)
                           VALUES(?,?,?,?,?);
                           """,mock_expenses)
        mock_protfolios = [
            (user_id, "APPLE", 10, 150.00, 'Positive'),
            (user_id, "NVIDEA", 5,170.00, 'Negative'),
            ]
        cursor.executemany(
            """INSERT OR IGNORE INTO portfolios(user_id, ticker, shares_owned, average_buy_price, ai_market_sentiment) VALUES(?,?,?,?,?)""",
            mock_protfolios
        )
        connection.commit()
        print("🎉 Success! Database successfully seeded with test profiles, expenses, and portfolios.")
    except sqlite3.Error as e:
        print(f"An error occurred while inserting test data: {e}")
    finally:
        connection.close()
if __name__=="__main__":
    setup_database()
    
