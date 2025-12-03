import pandas as pd

# Task 6:
# Add VALIDATED column based on manual-style logic:
# VALIDATED = 1 if SECURITY == 1 AND the title/body clearly looks security-related.
# Otherwise 0.

# Load Task 5 output (has ID, AGENT, TYPE, CONFIDENCE, SECURITY)
df5 = pd.read_csv("task5_merged_security.csv")
df5["ID"] = df5["ID"].astype(str)

# Load Task 1 output (has ID, TITLE, BODYSTRING)
df1 = pd.read_csv("task1_pull_requests.csv")
df1["ID"] = df1["ID"].astype(str)

# Merge title/body into Task 5 rows
merged = df5.merge(
    df1[["ID", "TITLE", "BODYSTRING"]],
    on="ID",
    how="left"
)

# Strong security keywords for VALIDATED decision
strong_keywords = [
    "heap buffer overflow",
    "buffer overflow",
    "overflow",
    "overrun",
    "underflow",
    "race condition",
    "data race",
    "race ",
    "racy",
    "stack overflow",
    "stack smash",
    "stack",
    "integer overflow",
    "integer underflow",
    "signedness",
    "xss",
    "cross site scripting",
    "cross-site scripting",
    "csrf",
    "xsrf",
    "injection",
    "sql injection",
    "command injection",
    "code injection",
    "exploit",
    "exploitable",
    "backdoor",
    "bypass",
    "unauthenticated",
    "unauthorized",
    "gain access",
    "privilege escalation",
    "permission issue",
    "denial of service",
    "dos",
    "crash",
    "deadlock",
    "vulnerability",
    "vulnerable",
    "security issue",
    "security fix",
    "security patch",
    "insecure",
    "breach",
    "threat"
]

def compute_validated(row):
    # If SECURITY is not set, automatically NOT validated
    sec = row.get("SECURITY", 0)
    try:
        sec_val = int(sec)
    except Exception:
        sec_val = 0

    if sec_val != 1:
        return 0

    # Combine title + body for inspection
    title = str(row.get("TITLE", ""))
    body = str(row.get("BODYSTRING", ""))
    text = (title + " " + body).lower()

    # If any strong security keyword is present, mark as VALIDATED
    for kw in strong_keywords:
        if kw in text:
            return 1

    # Otherwise treat as a false positive from keyword scan
    return 0

# Apply the validation logic
merged["VALIDATED"] = merged.apply(compute_validated, axis=1)

# Save final Task 6 CSV
output_file = "task6_validated.csv"
merged.to_csv(output_file, index=False)
print(f"Task 6 complete: {output_file} saved.")

# Optional: quick sanity check
print(merged[["ID", "AGENT", "TYPE", "CONFIDENCE", "SECURITY", "VALIDATED"]].head(20))
