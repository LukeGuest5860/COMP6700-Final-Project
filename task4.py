import pandas as pd
import re

# Load the pr_commit_details table
df_commit = pd.read_parquet("hf://datasets/hao-li/AIDev/pr_commit_details.parquet")

# Select relevant columns
df_task4 = df_commit[
    ["pr_id", "sha", "message", "filename", "status",
     "additions", "deletions", "changes", "patch"]
].copy()

# Function to clean patch text
def clean_patch(p):
    if pd.isna(p):
        return ""
    # Remove control characters, null bytes, weird unicode, ANSI, etc.
    p = re.sub(r'[\x00-\x1F\x7F]', ' ', p)  # control chars
    p = p.replace("\r", " ").replace("\t", " ")  # normalize whitespace
    return p.strip()

# Apply cleaning
df_task4["patch"] = df_task4["patch"].apply(clean_patch)

# Rename columns to match Task-4 spec
df_task4.rename(
    columns={
        "pr_id": "PRID",
        "sha": "PRSHA",
        "message": "PRCOMMITMESSAGE",
        "filename": "PRFILE",
        "status": "PRSTATUS",
        "additions": "PRADDS",
        "deletions": "PRDELSS",
        "changes": "PRCHANGECOUNT",
        "patch": "PRDIFF",
    },
    inplace=True
)

# Optional sanity check
print(df_task4.head(3))
print(df_task4.columns)

# Save CSV
df_task4.to_csv("task4_commit_details.csv", index=False)
print("Saved task4_commit_details.csv")