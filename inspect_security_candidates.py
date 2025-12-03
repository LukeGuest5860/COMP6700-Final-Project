import pandas as pd

# Load Task 1 (contains TITLE + BODYSTRING)
df1 = pd.read_csv("task1_pull_requests.csv")
df1["ID"] = df1["ID"].astype(str)

# Load Task 5 (contains ID + SECURITY)
df5 = pd.read_csv("task5_merged_security.csv")
df5["ID"] = df5["ID"].astype(str)

# Merge Title/Body into Task 5 rows
merged = df5.merge(
    df1[["ID", "TITLE", "BODYSTRING"]],
    on="ID",
    how="left"
)

# Filter SECURITY == 1
candidates = merged[merged["SECURITY"] == 1]

# Print them for inspection
for _, row in candidates.iterrows():
    print("=" * 80)
    print(f"ID: {row['ID']}")
    print(f"TITLE: {row['TITLE']}")
    print("\nBODYSTRING:")
    print(row['BODYSTRING'])
    print()