# SSH Honeypot Monitoring System

A Python-based cybersecurity project that simulates SSH login attempts, detects suspicious IP addresses, records security events, and displays monitoring information through a Flask web dashboard.

## Project Overview

The SSH Honeypot Monitoring System is designed to simulate SSH login attempts and monitor suspicious login activities.

The system accepts dummy usernames and manually entered source IP addresses, validates IP addresses, and records failed login attempts in an SQLite database.

It identifies potentially suspicious IP addresses based on repeated failed login attempts and generates security alerts. A Flask-based dashboard provides login records, security alerts, IP statistics, search functionality, filtering, and CSV report downloads.

**Note:** This project currently uses simulated login attempts. It does not operate as a live SSH server or capture actual SSH network traffic.

## Project Objectives

- Simulate multiple SSH login attempts using dummy usernames and source IP addresses.
- Validate IP addresses before recording login attempts.
- Record login attempts with timestamps.
- Store login information in an SQLite database.
- Detect suspicious IP addresses based on repeated failed login attempts.
- Generate security alerts when an IP reaches the configured threshold.
- Prevent duplicate security alerts.
- Display login records and security analytics through a web dashboard.
- Provide search and filtering functionality.
- Generate and download CSV reports.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application and dashboard |
| SQLite | Database management |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| CSV | Report generation |
| Git | Version control |
| GitHub | Project hosting |

## Key Features

### 1. SSH Login Attempt Simulation
Simulates multiple login attempts using dummy usernames and manually entered source IP addresses.

### 2. IP Address Validation
Validates IP addresses before saving login attempt records.

### 3. Database Logging
Stores login details, including username, source IP, timestamp, and login status, in an SQLite database.

### 4. Suspicious IP Detection
Counts failed login attempts for each IP address. An IP is classified as suspicious when it reaches the configured threshold of 3 failed attempts.

### 5. Duplicate Alert Prevention
Checks whether a security alert already exists for an IP address before saving another alert.

### 6. Flask Security Dashboard
Displays total login attempts, failed attempts, security alerts, login records, and IP statistics.

### 7. Search and Filtering
Allows users to search records using usernames or IP addresses and filter login records by status.

### 8. CSV Report Generation
Exports login attempt records into a CSV file and allows users to download the report directly from the dashboard.

## Dashboard Screenshots

### 1. Login Attempt Records and Security Alerts

Displays recorded login attempts, usernames, source IP addresses, timestamps, and login status.

![Login Records Dashboard](screenshots/dashboard-login-records.png)

### 2. Failed Login Attempts Filter

Displays login records filtered by failed login status.

![Failed Attempts Filter](screenshots/dashboard-failed-filter.png)

### 3. Successful Login Attempts Filter

Displays the search result when filtering for successful attempts. Since the current simulation records all attempts as FAILED, no matching records are found.

![Successful Attempts Filter](screenshots/dashboard-successful-filter.png)

## Project Structure

```text
SSH-Honeypot-Monitoring-System/
│
├── app.py
├── honeypot.py
├── database.py
├── detection.py
├── export_csv.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── dashboard.html
│
├── static/
│
├── screenshots/
│   ├── dashboard-login-records.png
│   ├── dashboard-failed-filter.png
│   └── dashboard-successful-filter.png
│
└── reports/
    └── login_attempts_report.csv
```

## How the System Works

1. The user starts the login attempt simulation.
2. The system accepts dummy usernames and source IP addresses.
3. The entered IP addresses are validated.
4. Failed login attempts are stored in the SQLite database.
5. The detection module counts failed login attempts for each IP address.
6. When an IP reaches 3 failed attempts, it is identified as suspicious.
7. The system checks for existing alerts to prevent duplicate entries.
8. The Flask dashboard displays login records, security alerts, and IP statistics.
9. Users can search and filter login records.
10. Users can download login attempt reports in CSV format.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/kamalesh-005/SSH-Honeypot-Monitoring-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd SSH-Honeypot-Monitoring-System
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

### Run the Login Simulation

```bash
python honeypot.py
```

Enter dummy usernames and test IP addresses when prompted.

### Run IP Address Detection

```bash
python detection.py
```

### Start the Flask Dashboard

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Expected Outcome

The project provides a simulated SSH login monitoring environment that records failed login attempts, detects suspicious IP addresses, prevents duplicate security alerts, and displays security information through a web dashboard.

It also provides searchable login records, IP statistics, and downloadable CSV reports.

## Future Enhancements

- Integrate a controlled live SSH honeypot environment.
- Implement real-time monitoring and notifications.
- Improve security analytics and visualizations.
- Add advanced suspicious activity detection.
- Introduce more detailed security reports.

## Learning Outcomes

Through this project, I learned:

- Python programming and input validation.
- SQLite database operations.
- Login activity monitoring and logging.
- Suspicious IP detection.
- Flask web application development.
- HTML and CSS dashboard development.
- CSV report generation.
- Git and GitHub version control.

## Disclaimer

This project is developed for educational and cybersecurity learning purposes. Login attempts are simulated using dummy data. It does not collect real passwords, provide unauthorized access, or operate as a live SSH honeypot.