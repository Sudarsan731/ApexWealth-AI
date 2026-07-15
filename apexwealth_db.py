import sqlite3
def setup_database():
    connection=sqlite3.connect("apexwealth.db")
    cursor=connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    print("Initializing ApexWelth AI database table")
    # 1.Creating user table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );"""
    )# 1.Creating expenses table 
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS expenses(
            expenses_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            raw_discription TEXT NOT NULL,
            ai_predicted_category TEXT DEFAULT 'Uncategorized',
            ai_confidence_score REAL DEFAULT 0.0,
            date_spent TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE 
    );"""
)# 2.Creating portfolios table
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS portfolios (
            asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            ticker TEXT NOT NULL, 
            shares_owned REAL NOT NULL CHECK(shares_owned > 0),
            average_buy_price REAL NOT NULL CHECK(average_buy_price > 0),
            ai_market_sentiment TEXT DEFAULT 'Neutral',
            last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(user_id) ON DELETE CASCADE
        );"""
)
    connection.commit()
    connection.close()
print("Database and tables created successfully")
if __name__=="__main__":
    setup_database()

