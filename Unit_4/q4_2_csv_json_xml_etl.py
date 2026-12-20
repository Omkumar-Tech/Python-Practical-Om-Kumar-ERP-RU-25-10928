# Name    : Om Kumar
# Roll No : ERP : RU-25-10928
# Unit    : 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

"""Create students.csv, compute stats, export filtered data to JSON, XML and HTML."""

import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
JSON_FILE = os.path.join(BASE, "students_clean.json")
XML_FILE = os.path.join(BASE, "students_clean.xml")
HTML_FILE = os.path.join(BASE, "students_report.html")

THRESHOLD = 60

DATA = [
    (1, "Aarav Mehta", "CSE", 82, "Pass"),
    (2, "Diya Sharma", "ECE", 74, "Pass"),
    (3, "Rohan Verma", "CSE", 45, "Fail"),
    (4, "Sneha Patel", "ME", 91, "Pass"),
    (5, "Kabir Singh", "ECE", 58, "Fail"),
    (6, "Ananya Rao", "CSE", 67, "Pass"),
    (7, "Vivaan Gupta", "ME", 39, "Fail"),
    (8, "Ishita Joshi", "CE", 88, "Pass"),
    (9, "Arjun Nair", "CE", 72, "Pass"),
    (10, "Meera Iyer", "ECE", 95, "Pass"),
    (11, "Yash Kapoor", "ME", 63, "Pass"),
    (12, "Tanvi Desai", "CSE", 55, "Fail"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(DATA)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = int(r["Score"])
    return rows


def statistics(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    stats = {
        "total_records": len(rows),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count_per_branch": {b: len(v) for b, v in groups.items()},
        "mean_per_branch": {b: round(sum(v) / len(v), 2) for b, v in groups.items()},
    }
    return stats


def export_json(records, stats):
    with open(JSON_FILE, "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "records": records}, f, indent=4)


def export_xml(records):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in records:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    ET.indent(root, space="    ")
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(records, stats):
    rows_html = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>" for r in records)
    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body {{ font-family: Arial, sans-serif; margin: 30px; }}
 table {{ border-collapse: collapse; width: 70%; }}
 th, td {{ border: 1px solid #999; padding: 8px 12px; text-align: left; }}
 th {{ background: #2c5282; color: white; }}
 tr:nth-child(even) {{ background: #edf2f7; }}
</style></head><body>
<h2>Students scoring {THRESHOLD} or above</h2>
<p>Records: {len(records)} | Overall mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']}</p>
<table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows_html}
</table></body></html>"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    stats = statistics(rows)
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]

    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)

    print("Summary statistics:")
    print(json.dumps(stats, indent=2))
    print(f"\n{len(filtered)} of {len(rows)} records have Score >= {THRESHOLD}")
    print("Created: students.csv, students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()
