import pandas as pd

# Load the all_repository table from HuggingFace
df_repo = pd.read_parquet("hf://datasets/hao-li/AIDev/all_repository.parquet")

# Select the required columns
df_task2 = df_repo[["id", "language", "stars", "url"]].copy()

# Rename columns to the required headers
df_task2.rename(
    columns={
        "id": "REPOID",
        "language": "LANG",
        "stars": "STARS",
        "url": "REPOURL",
    },
    inplace=True
)

# Optional sanity check
print(df_task2.head(3))
print(df_task2.columns)

# Save Task-2 CSV
df_task2.to_csv("task2_repositories.csv", index=False)

print("Saved task2_repositories.csv")