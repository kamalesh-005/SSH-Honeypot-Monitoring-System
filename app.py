
import sqlite3
from flask import Flask, render_template, request, send_file
from export_csv import export_login_records, CSV_FILE

app = Flask(__name__)

DB_NAME = "honeypot.db"


@app.route("/")
def dashboard():

    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()

    # Get search and filter values from browser
    search = request.args.get("search", "").strip()
    status_filter = request.args.get("status", "ALL")

    # Dashboard statistics
    cursor.execute("SELECT COUNT(*) FROM login_attempts")
    total_attempts = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM login_attempts
        WHERE status = 'FAILED'
    """)
    failed_attempts = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM alerts")
    total_alerts = cursor.fetchone()[0]

    # Security Analytics: Failed attempts grouped by IP
    cursor.execute("""
        SELECT source_ip, COUNT(*) AS failed_count
        FROM login_attempts
        WHERE status = 'FAILED'
        GROUP BY source_ip
        ORDER BY failed_count DESC
    """)

    ip_statistics = cursor.fetchall()

    # Count unique IP addresses
    cursor.execute("""
        SELECT COUNT(DISTINCT source_ip)
        FROM login_attempts
    """)

    total_unique_ips = cursor.fetchone()[0]

    # Find maximum failed attempts for threat visualization
    max_failed_attempts = max(
        [row[1] for row in ip_statistics],
        default=1
    )

    # Build login record search query safely
    query = """
        SELECT * FROM login_attempts
        WHERE (username LIKE ? OR source_ip LIKE ?)
    """

    search_value = f"%{search}%"
    parameters = [search_value, search_value]

    # Apply status filter
    if status_filter == "FAILED":
        query += " AND status = ?"
        parameters.append("FAILED")

    elif status_filter == "SUCCESS":
        query += " AND status = ?"
        parameters.append("SUCCESS")

    query += " ORDER BY id DESC"

    cursor.execute(query, parameters)
    login_records = cursor.fetchall()

    # Retrieve security alerts
    cursor.execute("""
        SELECT * FROM alerts
        ORDER BY id DESC
    """)

    alert_records = cursor.fetchall()

    connection.close()

    # Send all data to HTML dashboard
    return render_template(
        "dashboard.html",
        total_attempts=total_attempts,
        failed_attempts=failed_attempts,
        total_alerts=total_alerts,
        login_records=login_records,
        alert_records=alert_records,
        search=search,
        status_filter=status_filter,
        ip_statistics=ip_statistics,
        total_unique_ips=total_unique_ips,
        max_failed_attempts=max_failed_attempts
    )
# Download CSV Security Report
@app.route("/download-csv")
def download_csv():

    # Generate latest CSV report
    export_login_records()

    # Send CSV file to browser
    return send_file(
        CSV_FILE,
        as_attachment=True,
        download_name="login_attempts_report.csv",
        mimetype="text/csv"
    )


if __name__ == "__main__":
    app.run(debug=True)
