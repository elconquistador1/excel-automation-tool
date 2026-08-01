import glob
import pandas as pd

files = glob.glob("input/*.csv")

frames = []

for file in files:
    frames.append(pd.read_csv(file))

df = pd.concat(frames, ignore_index=True)

rows_before = len(df)

df = df.drop_duplicates()
rows_after_duplicates = len(df)

df = df.dropna(how="all")
rows_after_empty = len(df)

df = df.sort_values("Name")

print(f"Rows before: {rows_before}")
print(f"Duplicates removed: {rows_before - rows_after_duplicates}")
print(f"Empty rows removed: {rows_after_duplicates - rows_after_empty}")
print(f"Final rows: {rows_after_empty}")

print(df)

df.to_csv("output/cleaned.csv", index=False)

with open("output/report.txt", "w", encoding="utf-8") as report:
    report.write("Excel Automation Report\n")
    report.write("=" * 30 + "\n")
    report.write(f"Files processed: {len(files)}\n")
    report.write(f"Rows before: {rows_before}\n")
    report.write(f"Duplicates removed: {rows_before - rows_after_duplicates}\n")
    report.write(f"Empty rows removed: {rows_after_duplicates - rows_after_empty}\n")
    report.write(f"Final rows: {rows_after_empty}\n")

print("\nCleaned file saved!")