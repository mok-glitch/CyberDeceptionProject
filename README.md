# Cyber Deception — Safe Educational Simulation

**Project:** Cybersecurity Simulation — Fake Antivirus & Digital Forensics (educational)

**Tech stack:** Python, Tkinter (GUI), artifact generator, simple forensic analysis, (optional) report generation.

> **Safety note:** This repository contains a *simulated* fake-antivirus and synthetic artifact generator for learning and demonstration only. It does **not** perform real credential theft or send data anywhere. Do **not** use it against real users or systems.

---

## Project structure (expected files)
CyberDeceptionProject/
├── fake_antivirus.py # Tkinter GUI simulator (simple)
├── artifact_generator.py # Create synthetic logs & CSV exfil samples
├── forensic_analysis.py # Parse artifacts and create a summary (CSV)
├── requirements.txt
└── README.md

yaml
Copy code

(You may also have `bank_details.txt` and an `artifacts/` folder generated at runtime.)

---

## Requirements / Setup

1. (Recommended) Create and activate a virtual environment:

**Windows (PowerShell)**
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
macOS / Linux

bash
Copy code
python3 -m venv venv
source venv/bin/activate
Install dependencies:

bash
Copy code
pip install --upgrade pip
pip install -r requirements.txt
How to run (simple flow)
Run the GUI simulator (creates synthetic artifacts):

bash
Copy code
python fake_antivirus.py
In the GUI click Start Scan → Pay ₹999 & Remove Threat → enter any dummy card and CVV → Submit.

This will append to bank_details.txt (local) and call the artifact generator to create files in artifacts/ (e.g., scam_log.txt, exfil_simulated.csv).

Run forensic analysis (summarize artifacts):

bash
Copy code
python forensic_analysis.py
This reads artifacts/ and writes a summary (for example a CSV) with counts and extracted fields.

Files description
fake_antivirus.py — A minimal Tkinter UI that simulates a fake antivirus flow and calls artifact_generator.generate_artifacts() when "payment" is submitted. Intended for demos only.

artifact_generator.py — Creates artifacts/scam_log.txt and artifacts/exfil_simulated.csv filled with synthetic demo rows.

forensic_analysis.py — A simple data-parsing script (uses pandas) that reads the artifacts folder and outputs a summary (CSV/console).

requirements.txt — Python packages and pinned versions for reproducibility.

Development & extension ideas
Add a PDF report generator using reportlab and attach metadata with PyPDF2.

Improve the forensic analysis to extract IP patterns, timestamps and produce visual charts (matplotlib).

Add unit tests for the artifact parser.

Add a .gitignore (ignore venv/, __pycache__/, bank_details.txt, artifacts/).

Example .gitignore lines:

markdown
Copy code
venv/
__pycache__/
bank_details.txt
artifacts/
*.pyc
Notes & best practices
Do not use or adapt this code to collect real credentials or test on real users.

Keep any real sensitive data out of the repository; bank_details.txt and artifacts/ should be excluded via .gitignore if you push to GitHub.

If you plan to publish the repo, sanitize demo files and include the safety note in the README.