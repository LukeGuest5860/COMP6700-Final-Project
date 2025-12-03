import pandas as pd
import re

# --- Load Task 1 Output ---
df1 = pd.read_csv("task1_pull_requests.csv")
df1["ID"] = df1["ID"].astype(str)

# --- Load Task 3 Output ---
df3 = pd.read_csv("task3_pr_task_type.csv")
df3["PRID"] = df3["PRID"].astype(str)

# --- Merge on PR ID ---
df = df1.merge(df3, left_on="ID", right_on="PRID", how="left")

# --- SECURITY Keyword List ---
security_keywords = [
    "race","racy","buffer","overflow","stack","integer","signedness","underflow",
    "improper","unauthenticated","gain access","permission","cross site","css","xss",
    "denial service","dos","crash","deadlock","injection","request forgery","csrf",
    "xsrf","forged","security","vulnerability","vulnerable","exploit","attack",
    "bypass","backdoor","threat","expose","breach","violate","fatal","blacklist",
    "overrun","insecure"
]

pattern = re.compile("|".join(security_keywords), re.IGNORECASE)

def security_flag(row):
    text = f"{row['TITLE']} {row['BODYSTRING']}".lower()
    return 1 if pattern.search(text) else 0

df["SECURITY"] = df.apply(security_flag, axis=1)

# --- Final Columns Required ---
final_df = df[["ID", "AGENTNAME", "PRTYPE", "CONFIDENCE", "SECURITY"]].copy()
final_df.columns = ["ID", "AGENT", "TYPE", "CONFIDENCE", "SECURITY"]

# Save
final_df.to_csv("task5_merged_security.csv", index=False)
print("Task 5 complete: task5_merged_security.csv saved.")