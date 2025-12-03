import pandas as pd

# Load the parquet file from HuggingFace
df_pr = pd.read_parquet("hf://datasets/hao-li/AIDev/all_pull_request.parquet")

# Keep only the columns we need
df_task1 = df_pr[[
    "title",      # -> TITLE
    "id",         # -> ID
    "agent",      # -> AGENTNAME
    "body",       # -> BODYSTRING
    "repo_id",    # -> REPOID
    "repo_url"    # -> REPOURL
]]

# Rename columns to match the project spec exactly
df_task1 = df_task1.rename(columns={
    "title": "TITLE",
    "id": "ID",
    "agent": "AGENTNAME",
    "body": "BODYSTRING",
    "repo_id": "REPOID",
    "repo_url": "REPOURL"
})

# OPTIONAL: quick sanity check in the terminal
print(df_task1.head(3))
print(df_task1.columns)

# Save Task-1 output
df_task1.to_csv("task1_pull_requests.csv", index=False)
print("Saved task1_pull_requests.csv")