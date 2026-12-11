
import sqlite3

DB_NAME = "honeypot.db"


def create_database():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS login_attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            source_ip TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    # Create suspicious alerts table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_ip TEXT NOT NULL,
            failed_attempts INTEGER NOT NULL,
            alert_message TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

    print("Database and tables created successfully!")


def save_login_attempt(username, source_ip, timestamp, status):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO login_attempts
        (username, source_ip, timestamp, status)
        VALUES (?, ?, ?, ?)
    """, (username, source_ip, timestamp, status))

    connection.commit()
    connection.close()

    print("Login attempt saved to database!")


def view_login_attempts():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM login_attempts")
    records = cursor.fetchall()

    print("\n===== STORED LOGIN RECORDS =====")

    for record in records:
        print(record)

    print("\nTotal Database Records:", len(records))

    connection.close()


# Save suspicious IP alert
def save_alert(source_ip, failed_attempts, alert_message, timestamp):

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO alerts
        (source_ip, failed_attempts, alert_message, timestamp)
        VALUES (?, ?, ?, ?)
    """, (source_ip, failed_attempts, alert_message, timestamp))

    connection.commit()
    connection.close()

    print("Suspicious IP alert saved successfully!")


# Retrieve stored alerts
def view_alerts():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM alerts")
    records = cursor.fetchall()

    print("\n===== STORED SECURITY ALERTS =====")

    for record in records:
        print(record)

    print("\nTotal Security Alerts:", len(records))

    connection.close()


if __name__ == "__main__":
    create_database()
