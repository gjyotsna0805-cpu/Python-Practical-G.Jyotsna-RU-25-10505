
# Structured Data ETL Pipeline (CSV to JSON, XML and HTML)

import csv
import json
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path


# Step 1: Read CSV file

students = []

folder_path = Path(__file__).resolve().parent
csv_path = folder_path / "students.csv"

try:
    with open(csv_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        # Read and skip blank lines until the header is found
        header = next((row for row in reader if row), None)
        print("CSV Header:", header)

        if header != ["ID", "Name", "Branch", "Score", "Status"]:
            print("Invalid CSV header. Please check students.csv")
            raise SystemExit

        for row in reader:

            # Ignore empty rows
            if not row:
                continue

            try:
                student = {
                    "ID": int(row[0].strip()),
                    "Name": row[1].strip(),
                    "Branch": row[2].strip().upper(),
                    "Score": float(row[3].strip()),
                    "Status": row[4].strip().title()
                }

                students.append(student)

            except (ValueError, IndexError):
                print("Skipping invalid record:", row)

except FileNotFoundError:
    print("students.csv file not found!")
    raise SystemExit


# Step 2: Calculate summary statistics

groups = {}

for student in students:
    branch = student["Branch"]

    if branch not in groups:
        groups[branch] = []

    groups[branch].append(student["Score"])

print("\n========== SUMMARY STATISTICS ==========")

summary = {}

for branch, scores in groups.items():

    mean = sum(scores) / len(scores)
    minimum = min(scores)
    maximum = max(scores)
    count = len(scores)

    summary[branch] = {
        "Mean": round(mean, 2),
        "Minimum": minimum,
        "Maximum": maximum,
        "Count": count
    }

    print("\nBranch:", branch)
    print("Mean Score:", round(mean, 2))
    print("Minimum Score:", minimum)
    print("Maximum Score:", maximum)
    print("Student Count:", count)


# Step 3: Filter records using threshold

try:
    threshold = float(input("\nEnter minimum score threshold: "))

    cleaned_students = [
        student for student in students
        if student["Score"] >= threshold
    ]

except ValueError:
    print("Invalid threshold! Please enter a number.")
    raise SystemExit

print("\n========== FILTERED STUDENTS ==========")

for student in cleaned_students:
    print(student)


# Step 4: Export to JSON

json_data = {
    "summary": summary,
    "filtered_students": cleaned_students
}

json_path = folder_path / "cleaned_students.json"

with open(json_path, "w", encoding="utf-8") as file:
    json.dump(json_data, file, indent=4)

print("\nJSON file created successfully!")


# Step 5: Export to XML

root = ET.Element("StudentData")

summary_element = ET.SubElement(root, "Summary")

for branch, details in summary.items():

    branch_element = ET.SubElement(
        summary_element, "Branch", name=branch
    )

    for key, value in details.items():
        ET.SubElement(
            branch_element, key
        ).text = str(value)

records_element = ET.SubElement(root, "FilteredStudents")

for student in cleaned_students:

    student_element = ET.SubElement(
        records_element, "Student"
    )

    for key, value in student.items():
        ET.SubElement(
            student_element, key
        ).text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

xml_path = folder_path / "cleaned_students.xml"

tree.write(
    xml_path,
    encoding="utf-8",
    xml_declaration=True
)

print("XML file created successfully!")


# Step 6: Generate styled HTML report

html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Student ETL Report</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f6f9;
            padding: 25px;
        }

        h1, h2 {
            color: #243b55;
            text-align: center;
        }

        table {
            width: 90%;
            margin: 20px auto;
            border-collapse: collapse;
            background-color: white;
        }

        th, td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: center;
        }

        th {
            background-color: #243b55;
            color: white;
        }

        tr:nth-child(even) {
            background-color: #eaf0f6;
        }

        .pass {
            color: green;
            font-weight: bold;
        }

        .fail {
            color: red;
            font-weight: bold;
        }
    </style>
</head>

<body>

    <h1>Student ETL Pipeline Report</h1>

    <h2>Branch-wise Summary Statistics</h2>

    <table>
        <tr>
            <th>Branch</th>
            <th>Mean</th>
            <th>Minimum</th>
            <th>Maximum</th>
            <th>Count</th>
        </tr>
"""

for branch, details in summary.items():

    html_content += f"""
        <tr>
            <td>{escape(branch)}</td>
            <td>{details['Mean']}</td>
            <td>{details['Minimum']}</td>
            <td>{details['Maximum']}</td>
            <td>{details['Count']}</td>
        </tr>
    """

html_content += """
    </table>

    <h2>Filtered Student Records</h2>

    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Branch</th>
            <th>Score</th>
            <th>Status</th>
        </tr>
"""

for student in cleaned_students:

    status_class = (
        "pass" if student["Status"] == "Pass" else "fail"
    )

    html_content += f"""
        <tr>
            <td>{student['ID']}</td>
            <td>{escape(student['Name'])}</td>
            <td>{escape(student['Branch'])}</td>
            <td>{student['Score']}</td>
            <td class="{status_class}">
                {escape(student['Status'])}
            </td>
        </tr>
    """

html_content += """
    </table>

</body>
</html>
"""

html_path = folder_path / "student_report.html"

with open(html_path, "w", encoding="utf-8") as file:
    file.write(html_content)

print("HTML report created successfully!")


# Step 7: Final status

print("\n========== ETL PIPELINE COMPLETED ==========")

print("Total Records:", len(students))
print("Filtered Records:", len(cleaned_students))

print("\nGenerated Files:")
print("1. cleaned_students.json")
print("2. cleaned_students.xml")
print("3. student_report.html")

print("\nAll output files generated successfully!")
