# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

"""Generate server.log, analyse it, write report.txt and append to audit.txt."""

import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed",
             "Backup completed successfully", "Service started"],
    "WARNING": ["Disk usage above 80 percent", "Slow database query detected",
                "Memory usage high", "Retrying connection to server"],
    "ERROR": ["Database connection failed", "Request timeout occurred",
              "File not found", "Unhandled exception in payment service"],
}


def generate_log(lines=30):
    random.seed(42)                                   # reproducible output
    t = datetime(2026, 12, 20, 9, 0, 0)
    with open(LOG, "w") as f:                         # 'w' mode
        for _ in range(lines):
            t += timedelta(seconds=random.randint(5, 300))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            f.write(f"{t:%Y-%m-%d %H:%M:%S} {level} {random.choice(MESSAGES[level])}\n")


def analyse():
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(LOG, "r") as f:                         # 'r' mode
        for line in f:
            total_lines += 1
            total_chars += len(line)
            parts = line.split()
            total_words += len(parts)
            if len(parts) >= 3:
                levels[parts[2]] += 1
                msg = " ".join(parts[3:]).lower()
                words.update(re.findall(r"[a-z]+", msg))
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT, "w") as f:
        f.write("SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 34 + "\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels.get(lvl, 0)}\n")
        f.write("\nTop 5 most frequent words in messages:\n")
        for i, (w, c) in enumerate(top5, 1):
            f.write(f"  {i}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT, "a") as f:                       # 'a' mode
        f.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - log analysis executed\n")


def main():
    generate_log()
    lines, words, chars, levels, top5 = analyse()
    write_report(lines, words, chars, levels, top5)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
