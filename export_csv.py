
import sqlite3
import csv
import os


DB_NAME = "honeypot.db"

# Create reports folder path
REPORT_FOLDER = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "reports"
)

# CSV report file path
CSV_FILE = os.path.join(
    REPORT_FOLDER,
    "login_attempts_report.csv"
)


def export_login_records():

    # Create reports folder if it does not exist
    os.makedirs(REPORT_FOLDER, exist_ok=True)

    # Connect to SQLite database
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    # Retrieve all login records
    cursor.execute("""
        SELECT id, username, source_ip, timestamp, status
        FROM login_attempts
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    # Close database connection
    connection.close()

    # Write records into CSV file
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # CSV column headings
        writer.writerow([
            "ID",
            "Username",
            "Source IP",
            "Timestamp",
            "Status"
        ])

        # Write database records
        writer.writerows(records)

    print("CSV report generated successfully!")
    print("File location:", CSV_FILE)
    print("Total records exported:", len(records))


if __name__ == "__main__":
    export_login_records()
