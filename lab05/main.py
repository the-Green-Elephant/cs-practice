from pathlib import Path
from logstats import count_levels, top_errors, format_report


filename = input().strip()
log_path = Path(__file__).parent / filename

with open(log_path, encoding="utf-8") as log:
    counts = count_levels(log)

with open(log_path, encoding="utf-8") as log:
    errors = top_errors(log, 3)

total = sum(counts.values())

print(total)
print(counts.get("ERROR", 0))
print(counts.get("BROKEN", 0))

report = format_report(counts, errors)
report_path = Path(__file__).with_name("report.txt")
report_path.write_text(report, encoding="utf-8")
