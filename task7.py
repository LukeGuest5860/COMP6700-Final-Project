import pandas as pd
import json
from pathlib import Path
from os.path import basename

# Load Task 4 commit details
df = pd.read_csv("task4_commit_details.csv")

# Load Bandit results
bandit_file = Path("bandit_output.json")
if bandit_file.exists():
    with open(bandit_file, "r") as f:
        bandit = json.load(f)
else:
    bandit = {"results": []}

# Extract vulnerable filenames from Bandit
vuln_files = set()
for issue in bandit.get("results", []):
    fname = issue.get("filename")
    if fname:
        vuln_files.add(fname)
        vuln_files.add(basename(fname))

# Determine vulnerability for each PRFILE row
def is_vulnerable(row):
    prfile = row.get("PRFILE")
    if pd.isna(prfile):
        return 0
    prfile = str(prfile)

    # Rule 1: Must be a Python file
    if not prfile.endswith(".py"):
        return 0

    # Rule 2 + 3: Mark as 1 only if Bandit flagged it
    if prfile in vuln_files or basename(prfile) in vuln_files:
        return 1

    return 0

df["VULNERABLEFILE"] = df.apply(is_vulnerable, axis=1)

# Save output
df.to_csv("task7_commit_vulnerable.csv", index=False)
print("Task 7 complete: task7_commit_vulnerable.csv saved.")
print(df[["PRID", "PRFILE", "VULNERABLEFILE"]].head(20))