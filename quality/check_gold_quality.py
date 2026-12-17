import pandas as pd
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[1]
GOLD_DIR = BASE_DIR / "data" / "gold"
LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

report = []

csv_files = list(GOLD_DIR.rglob("*.csv"))

for file in csv_files:
    try:
        df = pd.read_csv(file)

        report.append({
            "file": str(file.relative_to(BASE_DIR)),
            "rows": len(df),
            "columns": len(df.columns),
            "missing_values": int(df.isnull().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum()),
            "status": "PASS" if len(df) > 0 else "FAIL"
        })

    except Exception as error:
        report.append({
            "file": str(file.relative_to(BASE_DIR)),
            "rows": 0,
            "columns": 0,
            "missing_values": 0,
            "duplicate_rows": 0,
            "status": f"ERROR: {error}"
        })

result = pd.DataFrame(report)

result.to_csv(LOG_DIR / "gold_quality_report.csv", index=False)

print("GOLD DATA QUALITY CHECK COMPLETED!")
print(result.to_string(index=False))
print("\nReport saved to:", LOG_DIR / "gold_quality_report.csv")