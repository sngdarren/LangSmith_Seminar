import sqlite3
import pandas as pd
import os

# === Config ===
csv_file = "AIResearch.csv"
db_file = "schedule.db"
table_name = "ai_research_jira"

# === Load CSV ===
df = pd.read_csv(csv_file)

# === Clean and Deduplicate Column Names ===
def clean_column(col):
    return col.strip().replace(" ", "_").replace("-", "_").replace("(", "").replace(")", "")

def deduplicate_columns(columns):
    seen = {}
    result = []
    for col in columns:
        clean_col = clean_column(col)
        if clean_col in seen:
            seen[clean_col] += 1
            clean_col = f"{clean_col}_{seen[clean_col]}"
        else:
            seen[clean_col] = 0
        result.append(clean_col)
    return result

df.columns = deduplicate_columns(df.columns)

# === Connect to DB ===
conn = sqlite3.connect(db_file)
cursor = conn.cursor()

# === Create Table ===
columns_sql = ",\n  ".join([f'"{col}" TEXT' for col in df.columns])
create_table_sql = f"""
CREATE TABLE IF NOT EXISTS {table_name} (
  {columns_sql}
);
"""
cursor.execute(create_table_sql)

# === Insert Data ===
placeholders = ", ".join(["?"] * len(df.columns))
insert_sql = f'INSERT INTO {table_name} VALUES ({placeholders})'
cursor.executemany(insert_sql, df.values.tolist())

conn.commit()
conn.close()

print(f"✅ Table '{table_name}' created and populated in '{db_file}' with {len(df)} rows.")
