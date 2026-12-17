import sys
from pathlib import Path
DEFAULT_SEVERITIES = ("WARNING", "ERROR", "CRITICAL")

def classify_line(line , severities=DEFAULT_SEVERITIES):
    tokens = {part.strip("[](),:") for part in line.split()}
    for severity in severities:
        if severity in tokens:
            return severity
    return None

def parse_log_file(file_path, severities=DEFAULT_SEVERITIES):
    total_lines = 0
    severity_counts = {}
    messages_counts = {}
    matches = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line_number, line in enumerate(f, start=1):
            total_lines += 1
            line = line.rstrip("\n\r")
            severity = classify_line(line, severities)
            if severity:
                severity_counts[severity]= severity_counts.get(severity, 0)+1
                matches.append((line_number, severity, line))
                messages_counts[line]= messages_counts.get(line, 0)+1
    return {
        "total_lines": total_lines,
        "severity_counts": severity_counts,
        "messages_counts": messages_counts,
        "matches": matches
    }
           
def main():
    if len(sys.argv)>1:
        file_path = sys.argv[1]
    else:
        print("Enter the path to the log file:")
        file_path = input().strip()
    result = parse_log_file(file_path)
    print(f"Total lines: {result['total_lines']}")
    print("Severity counts:")

    for severity, count in result["severity_counts"].items():
        print(f"  {severity}: {count}")
    print("Message counts:")
    for message, count in result["messages_counts"].items():
        print(f"  [{count}x] {message}")

    print("Matches:")
    for line_number, severity, line in result["matches"]:
        print(f"  Line {line_number} [{severity}]: {line}")

    report_path = Path("reports") / "report.txt"
    report_path.parent.mkdir(exist_ok=True)
    with open(report_path, "w", encoding="utf-8") as report_file:
        report_file.write(f"Total lines: {result['total_lines']}\n")
        report_file.write("Severity counts:\n")
        for severity, count in result["severity_counts"].items():
            report_file.write(f"  {severity}: {count}\n")
        report_file.write("Message counts:\n")
        for message, count in result["messages_counts"].items():
            report_file.write(f"  [{count}x] {message}\n")
        report_file.write("Matches:\n")
        for line_number, severity, line in result["matches"]:
            report_file.write(f"  Line {line_number} [{severity}]: {line}\n")

    print(f"\nReport saved to {report_path}")

if __name__ == "__main__":
    main()   