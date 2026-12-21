# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Server started on port 8080", "Backup completed successfully",
             "Cache refreshed", "Request processed successfully"],
    "WARNING": ["Disk usage above 80 percent", "Slow response from database", "Memory usage high",
                "Retrying failed request"],
    "ERROR": ["Database connection timeout", "Null pointer exception in payment module",
              "Failed to send email notification", "Request failed with status 500"],
}
STOPWORDS = {"the", "in", "to", "of", "a", "from", "on", "with"}


def generate_log(path, lines=25):
    random.seed(7)
    stamp = datetime(2026, 12, 19, 8, 0, 0)
    with open(path, "w") as f:                                     # write mode
        for _ in range(lines):
            stamp += timedelta(minutes=random.randint(1, 20), seconds=random.randint(0, 59))
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 3])[0]
            f.write(f"{stamp:%Y-%m-%d %H:%M:%S} | {level} | {random.choice(MESSAGES[level])}\n")


def analyze(path):
    total_lines = total_words = total_chars = 0
    levels = Counter()
    words = Counter()
    with open(path, "r") as f:                                     # read mode
        for line in f:
            total_lines += 1
            total_words += len(line.split())
            total_chars += len(line)
            parts = line.rstrip("\n").split(" | ", 2)
            if len(parts) == 3:
                levels[parts[1]] += 1
                words.update(w for w in re.findall(r"[a-z']+", parts[2].lower()) if w not in STOPWORDS)
    return total_lines, total_words, total_chars, levels, words.most_common(5)


def main():
    generate_log(LOG_FILE)
    lines, words, chars, levels, top5 = analyze(LOG_FILE)

    with open(REPORT_FILE, "w") as rep:                            # write mode
        rep.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 40 + "\n")
        rep.write(f"Total lines      : {lines}\nTotal words      : {words}\nTotal characters : {chars}\n\n")
        rep.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            rep.write(f"  {lvl:<8}: {levels[lvl]}\n")
        rep.write("\nTop 5 most frequent words:\n")
        for rank, (w, c) in enumerate(top5, 1):
            rep.write(f"  {rank}. {w:<15} {c}\n")

    with open(AUDIT_FILE, "a") as audit:                           # append mode
        audit.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - Log analysis executed on {os.path.basename(LOG_FILE)}\n")

    with open(REPORT_FILE) as rep:
        print(rep.read())
    print("Files created: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
