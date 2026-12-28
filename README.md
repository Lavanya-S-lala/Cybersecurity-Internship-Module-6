 HEAD
# Cybersecurity Log Analyzer & Threat Detection Dashboard

## Project Overview
A Python-based cybersecurity application that analyzes sample system logs, detects suspicious login activities, classifies threat levels, and displays security information through an interactive dashboard.

## Features
- Failed login detection
- Successful login tracking
- Suspicious IP address identification
- Threat severity classification
- Security report generation
- Interactive Streamlit dashboard
- CSV report download

## Technologies Used
- Python
- Streamlit
- Pandas
- Ubuntu Linux
- CSV

## Project Structure
```text
Module06/
├── app/
│   ├── log_analyzer.py
│   └── dashboard.py
├── logs/
│   └── sample.log
├── reports/
│   ├── security_report.csv
│   └── testing_report.txt
├── screenshots/
├── documentation/
└── README.md
```

## How to Run

1. Activate the virtual environment.
2. Install dependencies using `pip install streamlit pandas`.
3. Run `python3 app/log_analyzer.py`.
4. Start the dashboard using `streamlit run app/dashboard.py`.

## Testing
The application was tested using sample authentication logs to verify failed login detection, successful login tracking, threat classification, and CSV report generation.

## Disclaimer
This project uses sample log data for educational and demonstration purposes. It does not perform real-world intrusion detection.

## Author
Lavanya S

# Cybersecurity-Internship-Module-6
Cybersecurity Log Analyzer and Threat Detection Dashboard94a52b99f39f80f6f8c1f57c4386f1aafced5ff5
