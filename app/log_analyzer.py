import re
import csv
from collections import Counter

file_path = "logs/sample.log"
report_path = "reports/security_report.csv"

failed_attempts = Counter()
successful_attempts = Counter()

with open(file_path, "r") as file:
    for line in file:

        match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)

        if match:
            ip = match.group(1)

            if "Failed password" in line:
                failed_attempts[ip] += 1

            elif "Accepted password" in line:
                successful_attempts[ip] += 1

print("\n===== ADVANCED THREAT DETECTION =====")

report = []

all_ips = set(failed_attempts) | set(successful_attempts)

for ip in all_ips:
    failed = failed_attempts[ip]
    success = successful_attempts[ip]

    if failed >= 5:
        severity = "HIGH"
    elif failed >= 3:
        severity = "MEDIUM"
    elif failed > 0:
        severity = "LOW"
    else:
        severity = "NORMAL"

    print("\nIP Address:", ip)
    print("Failed Logins:", failed)
    print("Successful Logins:", success)
    print("Threat Level:", severity)

    report.append([
        ip, failed, success, severity
    ])

with open(report_path, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "IP Address",
        "Failed Logins",
        "Successful Logins",
        "Threat Level"
    ])

    writer.writerows(report)

print("\nSecurity report generated successfully!")
print("Saved at:", report_path)
