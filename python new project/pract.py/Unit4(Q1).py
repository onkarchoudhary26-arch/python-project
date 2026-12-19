#Multi-File Log Analyzer & Report Generator
#Text File Modes (r/w/a), File Objects & Context Managers

from datetime import datetime
from collections import Counter
import re

# 1. Create server.log with 20 lines
messages = [
    "INFO Server started successfully",
    "INFO User login successful",
    "WARNING High memory usage",
    "ERROR Database connection failed",
    "INFO Request processed successfully",
    "INFO User logout successful",
    "WARNING Disk space low",
    "ERROR Server timeout occurred",
    "INFO Database connected successfully",
    "INFO New user registered",
    "WARNING High CPU usage",
    "ERROR File not found",
    "INFO Server running normally",
    "INFO Request received",
    "WARNING Network connection slow",
    "ERROR Database query failed",
    "INFO User login successful",
    "WARNING Memory usage high",
    "ERROR Server connection lost",
    "INFO Request processed successfully"
]

# Write mode (w)
with open("server.log", "w") as file:
    for msg in messages:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{timestamp} {msg}\n")

# 2. Read server.log
with open("server.log", "r") as file:
    lines = file.readlines()

# 3. Count lines, words, characters
total_lines = len(lines)
total_words = sum(len(line.split()) for line in lines)
total_chars = sum(len(line) for line in lines)

# 4. Count severity levels
info = warning = error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    elif "WARNING" in line:
        warning += 1
    elif "ERROR" in line:
        error += 1

# 5. Top 5 frequent words (messages only)
all_words = []

for line in lines:
    message = line.split(" ", 3)[-1]
    words = re.findall(r"[a-zA-Z]+", message.lower())
    all_words.extend(words)

top_words = Counter(all_words).most_common(5)

# 6. Write report.txt
with open("report.txt", "w") as file:
    file.write("===== SERVER LOG REPORT =====\n")
    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_chars}\n")

    file.write("\nSeverity Counts:\n")
    file.write(f"INFO: {info}\n")
    file.write(f"WARNING: {warning}\n")
    file.write(f"ERROR: {error}\n")

    file.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        file.write(f"{word}: {count}\n")

# 7. Append audit timestamp
with open("audit.txt", "a") as file:
    file.write(
        f"Report generated at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
    )

print("Server Log Analysis Completed!")
print("Report saved in report.txt")
print("Audit saved in audit.txt")