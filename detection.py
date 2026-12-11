
import sqlite3
from datetime import datetime

from database import save_alert

DB_NAME = "honeypot.db"
THRESHOLD = 3


def detect_suspicious_ips():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT source_ip, COUNT(*)
        FROM login_attempts
        WHERE status = 'FAILED'
        GROUP BY source_ip
    """)

    records = cursor.fetchall()

    print("\n===== IP ADDRESS DETECTION =====")

    suspicious_found = False

    for ip, attempts in records:

        print("\nIP Address:", ip)
        print("Failed Attempts:", attempts)

        if attempts >= THRESHOLD:

            suspicious_found = True

            cursor.execute("""
                SELECT COUNT(*)
                FROM alerts
                WHERE source_ip = ?
            """, (ip,))

            existing_alert = cursor.fetchone()[0]

            if existing_alert == 0:

                print("Alert: SUSPICIOUS IP DETECTED!")

                alert_message = "Suspicious IP detected"

                timestamp = datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                )

                save_alert(
                    ip,
                    attempts,
                    alert_message,
                    timestamp
                )

                print("New security alert saved successfully!")

            else:
                print("Alert already exists. Duplicate prevented!")

        else:
            print("Status: Normal")

    connection.close()

    if not suspicious_found:
        print("\nNo suspicious IP addresses detected.")


if __name__ == "__main__":
    detect_suspicious_ips()
