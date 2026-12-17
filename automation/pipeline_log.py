import csv
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[1]
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIR / "pipeline_log.csv"


def log_pipeline_step(step_name, status, message=""):
    file_exists = LOG_FILE.exists()

    with LOG_FILE.open("a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "step_name",
                "status",
                "message"
            ])

        writer.writerow([
            datetime.now().isoformat(),
            step_name,
            status,
            message
        ])

    print(f"LOG: {step_name} - {status}")