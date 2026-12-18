# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit: 4 | Question: 4.2
"""CSV to cleaned JSON, XML and HTML ETL pipeline."""

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape

FIELDS = ["ID", "Name", "Branch", "Score", "Status"]
SAMPLE = [
    ["101", "Aarav", "CSE", "92", "Pass"], ["102", "Diya", "ECE", "76", "Pass"],
    ["103", "Ishaan", "CSE", "58", "Pass"], ["104", "Sara", "IT", "88", "Pass"],
    ["105", "Kabir", "ECE", "41", "Pass"], ["106", "Mira", "CSE", "95", "Pass"],
    ["107", "Arjun", "IT", "33", "Fail"], ["108", "Tara", "ECE", "81", "Pass"],
    ["109", "Dev", "CSE", "67", "Pass"], ["110", "Riya", "IT", "73", "Pass"],
    ["111", "Neil", "ECE", "54", "Pass"], ["112", "Anya", "CSE", "99", "Pass"],
]

def main():
    with open("students.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f); writer.writerow(FIELDS); writer.writerows(SAMPLE)

    with open("students.csv", newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    for row in records:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
    threshold = float(input("Minimum score threshold (default 60): ") or 60)
    filtered = [r for r in records if r["Score"] >= threshold]
    scores = [r["Score"] for r in records]
    groups = {}
    for row in records: groups.setdefault(row["Branch"], []).append(row["Score"])
    print("Count:", len(records), "Mean:", round(statistics.mean(scores), 2),
          "Min:", min(scores), "Max:", max(scores))
    print("Branch summary:", {k: {"count": len(v), "mean": round(statistics.mean(v), 2)}
                              for k, v in groups.items()})

    with open("cleaned_students.json", "w", encoding="utf-8") as f:
        json.dump(filtered, f, indent=4)

    root = ET.Element("Students")
    for row in filtered:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

    headers = "".join(f"<th>{escape(field)}</th>" for field in FIELDS)
    body = "".join("<tr>" + "".join(f"<td>{escape(str(row[field]))}</td>" for field in FIELDS) + "</tr>"
                   for row in filtered)
    html = f"""<!doctype html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:2rem}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #bbb;padding:9px;text-align:left}}th{{background:#234}}
tr:nth-child(even){{background:#eee}}</style></head><body><h1>Filtered Student Report</h1>
<p>Score threshold: {threshold}</p><table><thead><tr>{headers}</tr></thead><tbody>{body}</tbody></table>
</body></html>"""
    with open("student_report.html", "w", encoding="utf-8") as f: f.write(html)
    print(f"Exported {len(filtered)} qualifying records to JSON, XML and HTML.")

if __name__ == "__main__":
    main()
