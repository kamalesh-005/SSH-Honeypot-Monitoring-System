
import ipaddress
from datetime import datetime

from database import create_database, save_login_attempt


def simulate_ssh_login():

    print("\n===== SSH HONEYPOT MONITORING =====")

    attempts = []

    try:
        total_attempts = int(
            input("How many login attempts do you want to simulate? ")
        )

        if total_attempts <= 0:
            print("Please enter a positive number.")
            return

    except ValueError:
        print("Error: Please enter a valid number.")
        return

    for i in range(total_attempts):

        print(f"\n----- LOGIN ATTEMPT {i + 1} -----")

        username = input("Enter dummy username: ").strip()
        source_ip = input("Enter simulated source IP: ").strip()

        if not username:
            print("Error: Username cannot be empty.")
            continue

        try:
            source_ip = str(ipaddress.ip_address(source_ip))
        except ValueError:
            print("Error: Invalid IP address.")
            continue

        login_status = "FAILED"

        timestamp = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

        attempt = {
            "username": username,
            "source_ip": source_ip,
            "timestamp": timestamp,
            "status": login_status
        }

        attempts.append(attempt)

        # Save login attempt into SQLite database
        save_login_attempt(
            username,
            source_ip,
            timestamp,
            login_status
        )

        print("Username:", username)
        print("Source IP:", source_ip)
        print("Timestamp:", timestamp)
        print("Login Status:", login_status)

    # Calculate statistics
    failed_attempts = sum(
        1 for attempt in attempts
        if attempt["status"] == "FAILED"
    )

    unique_ips = set(
        attempt["source_ip"] for attempt in attempts
    )

    print("\n===== LOGIN ATTEMPT SUMMARY =====")

    print("Total Recorded Attempts:", len(attempts))
    print("Total Failed Attempts:", failed_attempts)
    print("Unique IP Addresses:", len(unique_ips))

    print("\n===== DETAILED LOGIN RECORDS =====")

    for i, attempt in enumerate(attempts, start=1):

        print(f"\nAttempt {i}")
        print("Username:", attempt["username"])
        print("IP Address:", attempt["source_ip"])
        print("Timestamp:", attempt["timestamp"])
        print("Status:", attempt["status"])


if __name__ == "__main__":

    create_database()
    simulate_ssh_login()
