# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 4 | Question: 4.1
"""Generate and analyze a sample server log; create report and audit files."""

from collections import Counter
from datetime import datetime

SAMPLE_LOGS = [
    "2026-12-18 09:00:01 INFO Server started successfully",
    "2026-12-18 09:01:12 INFO User login successful",
    "2026-12-18 09:02:15 WARNING High memory usage detected",
    "2026-12-18 09:03:18 ERROR Database connection failed",
    "2026-12-18 09:04:20 INFO Database connection restored",
    "2026-12-18 09:05:22 INFO Request processed successfully",
    "2026-12-18 09:06:25 WARNING Slow response from payment service",
    "2026-12-18 09:07:30 ERROR Payment request timeout",
    "2026-12-18 09:08:31 INFO User logout successful",
    "2026-12-18 09:09:35 INFO Cache refreshed",
    "2026-12-18 09:10:40 WARNING Disk space running low",
    "2026-12-18 09:11:44 INFO Backup started",
    "2026-12-18 09:12:48 INFO Backup completed successfully",
    "2026-12-18 09:13:51 ERROR File permission denied",
    "2026-12-18 09:14:55 INFO Server health check passed",
    "2026-12-18 09:15:59 WARNING Retry limit approaching",
    "2026-12-18 09:16:03 INFO Request processed successfully",
    "2026-12-18 09:17:07 ERROR Service unavailable",
    "2026-12-18 09:18:11 INFO User login successful",
    "2026-12-18 09:19:15 INFO Server running normally",
]

def main():
    with open("server.log", "w", encoding="utf-8") as log:
        log.write("\n".join(SAMPLE_LOGS) + "\n")

    with open("server.log", "r", encoding="utf-8") as log:
        lines = log.readlines()

    severity = Counter()
    words = Counter()
    for line in lines:
        parts = line.split()
        if len(parts) >= 3 and parts[2] in {"INFO", "WARNING", "ERROR"}:
            severity[parts[2]] += 1
        words.update(word.strip(".,:;!?()[]").lower() for word in parts[3:])

    report = [
        "SERVER LOG ANALYSIS REPORT",
        f"Total lines: {len(lines)}",
        f"Total words: {sum(len(line.split()) for line in lines)}",
        f"Total characters: {sum(len(line) for line in lines)}",
        "Severity counts:",
        *(f"  {level}: {severity[level]}" for level in ("INFO", "WARNING", "ERROR")),
        "Top 5 frequent message words:",
        *(f"  {word}: {count}" for word, count in words.most_common(5)),
    ]
    with open("report.txt", "w", encoding="utf-8") as output:
        output.write("\n".join(report) + "\n")
    with open("audit.txt", "a", encoding="utf-8") as audit:
        audit.write(f"Executed at {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report))
    print("Created server.log, report.txt and updated audit.txt.")

if __name__ == "__main__":
    main()
