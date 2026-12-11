# SSH Honeypot Monitoring System

## Project Overview

The **SSH Honeypot Monitoring System** is a Python-based cybersecurity project designed to simulate SSH login attempts, record suspicious login activities, and identify potentially suspicious IP addresses.

The system stores login attempt information in an SQLite database and provides a Flask-based web dashboard to monitor login records, view security alerts, analyze IP addresses, and download CSV reports.

**Note:** This project currently uses simulated login attempts. It does not operate as a live SSH server or capture actual SSH network traffic.

## Project Objectives

- Simulate multiple SSH login attempts using dummy usernames and source IP addresses.
- Record login attempts with timestamps.
- Store login information permanently using SQLite.
- Identify IP addresses with repeated failed login attempts.
- Generate security alerts when an IP reaches the defined threshold.
- Prevent duplicate security alerts.
- Display login records and security analytics through a web dashboard.
- Allow users to search and filter login records.
- Generate and download CSV reports.

## Features

### 1. Login Attempt Simulation
Simulates multiple login attempts using dummy usernames and manually entered source IP addresses.

### 2. IP Address Validation
Validates entered IP addresses before recording login attempts.

### 3. Database Logging
Stores login information, including username, source IP, timestamp, and login status, in an SQLite database.

### 4. Suspicious IP Detection
Counts failed login attempts for each IP address. An IP address is classified as suspicious when it reaches the configured threshold of 3 failed attempts.

### 5. Duplicate Alert Prevention
Checks whether a security alert already exists for an IP address before saving another alert.

### 6. Flask Security Dashboard
Displays login records, security alerts, total attempts, failed attempts, and IP statistics.

### 7. Search and Filtering
Allows users to search login records using usernames or IP addresses and filter records by login status.

### 8. CSV Report Generation
Exports login attempt records into a CSV file that can be downloaded from the dashboard.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web dashboard |
| SQLite | Database storage |
| HTML | Dashboard structure |
| CSS | Dashboard styling |
| CSV | Report generation |
| Git and GitHub | Version control and project hosting |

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
├── honeypot.db
│
├── templates/
│   └── dashboard.html
│
├── static/
│
└── reports/
    └── login_attempts_report.csv
```

## How the System Works

1. The user starts the login attempt simulation.
2. The system accepts dummy usernames and source IP addresses.
3. IP addresses are validated.
4. Failed login attempts are stored in the SQLite database.
5. The detection module counts failed attempts for each IP address.
6. When an IP reaches 3 failed attempts, the system identifies it as suspicious.
7. The system checks for an existing alert to prevent duplicates.
8. The Flask dashboard displays login records, alerts, and analytics.
9. Users can search records and download CSV reports.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the Project Folder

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

### Run IP Detection

```bash
python detection.py
```

### Start the Flask Dashboard

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5000
```

## Expected Outcome

The project provides a simulated SSH login monitoring environment that records failed login attempts, detects suspicious IP addresses, prevents duplicate alerts, and displays security information through a web dashboard.

It also provides searchable login records and downloadable CSV reports for basic security monitoring and analysis.

## Future Enhancements

- Integrate a controlled live SSH honeypot environment.
- Add real-time monitoring and notifications.
- Improve security analytics and visualization.
- Add advanced suspicious activity detection.
- Introduce more detailed security reports.

## Disclaimer

This project is developed for educational and cybersecurity learning purposes. Login attempts are simulated using dummy data. It is not intended to collect real passwords or unauthorized access information.
