
import os
import csv
import random
from datetime import datetime

def _random_user():
    return f"user_{random.randint(1000,9999)}"

def generate_artifacts(folder="artifacts", exfil_rows=5):
    os.makedirs(folder, exist_ok=True)

    # 1) append a log entry
    log_file = os.path.join(folder, "scam_log.txt")
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().isoformat(sep=' ', timespec='seconds')}] FakeAV scam attempt detected - simulated card exfiltration\n")

    # 2) generate a fake "exfil" CSV (non-sensitive dummy values)
    csv_path = os.path.join(folder, "exfil_simulated.csv")
    write_header = not os.path.exists(csv_path)
    with open(csv_path, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.writer(csvfile)
        if write_header:
            writer.writerow(["record_id", "username", "note"])
        start_id = sum(1 for _ in open(csv_path, "r", encoding="utf-8")) if os.path.exists(csv_path) else 0
        for i in range(exfil_rows):
            rid = start_id + i + 1
            writer.writerow([rid, _random_user(), "simulated_data"])

    print(f"Artifacts written: {log_file}, {csv_path}")
    return {"log": log_file, "csv": csv_path}

# quick test when run directly
if __name__ == "__main__":
    generate_artifacts()
