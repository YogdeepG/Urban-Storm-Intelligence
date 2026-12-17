from pipeline_log import log_pipeline_step
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

steps = [
    ("Clean NYC 311 data", "transformations/clean_nyc311.py"),
    ("Build NYC 311 Gold data", "transformations/build_gold.py"),
    ("Analyse street obstructions", "transformations/analyze_obstructions.py"),
    ("Process NOAA weather data", "transformations/process_noaa.py"),
    ("Build NOAA Gold data", "transformations/build_noaa_gold.py"),
    ("Upload NOAA data to MinIO", "ingestion/upload_noaa_minio.py"),
    ("Upload NOAA Gold data to MinIO", "ingestion/upload_gold_minio.py"),
    ("Analyse storm impact", "transformations/analyze_storm_impact.py"),
    ("Upload Storm Impact data to MinIO", "ingestion/upload_storm_impact_minio.py"),
    ("Analyse street obstructions", "transformations/analyze_obstructions.py"),
    ("Upload obstruction data to MinIO", "ingestion/upload_obstructions_minio.py"),
    ("Validate Gold data quality", "quality/check_gold_quality.py"),
]

for name, script in steps:
    print("\n" + "=" * 50)
    print(f"STARTING: {name}")
    print("=" * 50)

    result = subprocess.run(
        [sys.executable, str(BASE_DIR / script)],
        cwd=BASE_DIR
    )

    if result.returncode != 0:
        log_pipeline_step(
            name, "FAILED", f"Exit code: {result.returncode}"
        )
        print(f"\nPIPELINE FAILED: {name}")
        sys.exit(result.returncode)

    log_pipeline_step(name, "SUCCESS", "Step completed successfully")

print("\nALL PIPELINE STEPS COMPLETED SUCCESSFULLY!")
