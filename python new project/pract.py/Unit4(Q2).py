#Structured Data ETL Pipeline (CSV → JSON & XML)
#CSV, JSON, XML & HTML File Handling

import csv
import json
import xml.etree.ElementTree as ET
from html import escape

# 1. Create CSV file with 10 student records
students = [
    [101, "Rahul", "CSE", 85, "Pass"],
    [102, "Priya", "IT", 92, "Pass"],
    [103, "Aman", "CSE", 45, "Pass"],
    [104, "Neha", "ECE", 78, "Pass"],
    [105, "Rohit", "IT", 35, "Fail"],
    [106, "Simran", "CSE", 88, "Pass"],
    [107, "Karan", "ECE", 55, "Pass"],
    [108, "Pooja", "IT", 95, "Pass"],
    [109, "Ankit", "CSE", 30, "Fail"],
    [110, "Sneha", "ECE", 82, "Pass"]
]

with open("students.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    writer.writerows(students)

# 2. Read CSV file
records = []

with open("students.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = int(row["Score"])
        records.append(row)

# 3. Summary statistics
scores = [r["Score"] for r in records]

print("===== SUMMARY REPORT =====")
print("Total Students:", len(records))
print("Mean Score:", sum(scores) / len(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# 4. Count per branch
branches = {}

for r in records:
    branch = r["Branch"]
    branches[branch] = branches.get(branch, 0) + 1

print("Students per Branch:", branches)

# 5. Filter students with score >= 60
threshold = 60

filtered = [
    r for r in records
    if r["Score"] >= threshold
]

print("Students Scoring >= 60:", len(filtered))

# 6. Export JSON
with open("students.json", "w", encoding="utf-8") as f:
    json.dump(filtered, f, indent=4, ensure_ascii=False)

# 7. Export XML
root = ET.Element("Students")

for r in filtered:
    student = ET.SubElement(root, "Student")

    for key, value in r.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
ET.indent(tree, space="    ")

tree.write(
    "students.xml",
    encoding="utf-8",
    xml_declaration=True
)

# 8. Export styled HTML report
html = """
<html>
<head>
<title>Student Report</title>
<style>
body {
    font-family: Arial;
    background-color: #f2f2f2;
    padding: 20px;
}
table {
    width: 80%;
    border-collapse: collapse;
    background-color: white;
}
th {
    background-color: #4CAF50;
    color: white;
}
th, td {
    border: 1px solid black;
    padding: 10px;
    text-align: center;
}
</style>
</head>
<body>
<h2>Student Performance Report</h2>
<table>
<tr>
<th>ID</th>
<th>Name</th>
<th>Branch</th>
<th>Score</th>
<th>Status</th>
</tr>
"""

for r in filtered:
    html += "<tr>"
    for value in r.values():
        html += f"<td>{escape(str(value))}</td>"
    html += "</tr>"

html += """
</table>
</body>
</html>
"""

with open("students.html", "w", encoding="utf-8") as f:
    f.write(html)

print("\nFiles Created Successfully!")
print("1. students.csv")
print("2. students.json")
print("3. students.xml")
print("4. students.html")