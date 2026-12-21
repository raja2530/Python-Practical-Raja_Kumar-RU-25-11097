# Name: Raja Kumar Bhagat
# Erp ID: 11097
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)
import csv
import html
import json
import os
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 70

SAMPLE = [
    (1, "Aarav Sharma", "CSE", 88, "Pass"), (2, "Diya Patel", "ECE", 76, "Pass"),
    (3, "Kabir Singh", "CSE", 54, "Pass"), (4, "Meera Nair", "ME", 91, "Pass"),
    (5, "Rohan Gupta", "ECE", 38, "Fail"), (6, "Sneha Reddy", "CSE", 67, "Pass"),
    (7, "Vikram Joshi", "ME", 72, "Pass"), (8, "Ananya Das", "CE", 83, "Pass"),
    (9, "Ishaan Verma", "CE", 45, "Pass"), (10, "Pooja Mishra", "ECE", 95, "Pass"),
    (11, "Arjun Rao", "ME", 33, "Fail"), (12, "Kavya Iyer", "CSE", 79, "Pass"),
]


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(SAMPLE)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"], r["Score"] = int(r["ID"]), float(r["Score"])
    return rows


def summary(rows):
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    stats = {b: {"count": len(s), "mean": round(statistics.mean(s), 2), "min": min(s), "max": max(s)}
             for b, s in groups.items()}
    overall = {"count": len(rows), "mean": round(statistics.mean(r["Score"] for r in rows), 2),
               "min": min(r["Score"] for r in rows), "max": max(r["Score"] for r in rows)}
    return overall, stats


def export_json(rows, path):
    with open(path, "w") as f:
        json.dump(rows, f, indent=4)


def export_xml(rows, path):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)


def export_html(rows, overall, stats, path):
    head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
    body = "".join(
        "<tr>" + "".join(f"<td>{html.escape(str(r[k]))}</td>" for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>"
        for r in rows)
    grp = "".join(f"<tr><td>{b}</td><td>{s['count']}</td><td>{s['mean']}</td><td>{s['min']}</td><td>{s['max']}</td></tr>"
                  for b, s in sorted(stats.items()))
    page = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>
 body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f9; }}
 h1, h2 {{ color: #2c3e50; }}
 table {{ border-collapse: collapse; margin-bottom: 25px; width: 70%; background: #fff; }}
 th {{ background: #2c3e50; color: #fff; padding: 10px; }}
 td {{ padding: 8px; border-bottom: 1px solid #ddd; text-align: center; }}
 tr:nth-child(even) {{ background: #eef2f7; }}
</style></head><body>
<h1>Students scoring &ge; {THRESHOLD}</h1>
<table><tr>{head}</tr>{body}</table>
<h2>Branch summary (all students)</h2>
<table><tr><th>Branch</th><th>Count</th><th>Mean</th><th>Min</th><th>Max</th></tr>{grp}</table>
<p>Overall: count={overall['count']}, mean={overall['mean']}, min={overall['min']}, max={overall['max']}</p>
</body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)


def main():
    create_csv()
    rows = read_csv()
    overall, stats = summary(rows)
    print("Overall statistics:", overall)
    for branch, s in sorted(stats.items()):
        print(f"  {branch:<4} -> {s}")

    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\nRecords with score >= {THRESHOLD}: {len(filtered)}")

    export_json(filtered, os.path.join(BASE, "students_filtered.json"))
    export_xml(filtered, os.path.join(BASE, "students_filtered.xml"))
    export_html(filtered, overall, stats, os.path.join(BASE, "students_report.html"))
    print("Exported: students_filtered.json, students_filtered.xml, students_report.html")


if __name__ == "__main__":
    main()
