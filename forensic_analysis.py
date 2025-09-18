# forensic_analysis.py
import os, pandas as pd

def analyze_artifacts(folder="artifacts"):
    log_file = os.path.join(folder, "scam_log.txt")
    if not os.path.exists(log_file):
        print("No artifacts found. Run fake_antivirus first.")
        return

    with open(log_file) as f:
        logs = f.readlines()

    df = pd.DataFrame({"Events": logs})
    summary = os.path.join(folder, "forensic_summary.csv")
    df.to_csv(summary, index=False)
    print(f"Forensic summary saved to {summary}")

if __name__ == "__main__":
    analyze_artifacts()
