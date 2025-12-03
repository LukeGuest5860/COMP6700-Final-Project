import pandas as pd

# Load the pr_task_type table from HuggingFace
df_type = pd.read_parquet("hf://datasets/hao-li/AIDev/pr_task_type.parquet")

# Select required columns
df_task3 = df_type[["id", "title", "reason", "type", "confidence"]].copy()

# Rename columns to match Task-3 spec
df_task3.rename(
    columns={
        "id": "PRID",
        "title": "PRTITLE",
        "reason": "PRREASON",
        "type": "PRTYPE",
        "confidence": "CONFIDENCE",
    },
    inplace=True
)

# Quick sanity check
print(df_task3.head(3))
print(df_task3.columns)

# Save Task-3 output
df_task3.to_csv("task3_pr_task_type.csv", index=False)
print("Saved task3_pr_task_type.csv")