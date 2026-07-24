import pandas as pd
import json

# ملف JSON الأصلي
file_path = "Electronics_5.json"

rows = []

with open(file_path, "r", encoding="utf-8") as f:
    for line in f:
        data = json.loads(line)

        item_id = data.get("asin")
        name = data.get("title")
        category = "Unknown"

        if item_id and name:
            rows.append([item_id, name, category])

df = pd.DataFrame(rows, columns=["item_id", "item_name", "category"])

# حذف التكرار
df = df.drop_duplicates(subset=["item_id"])

df.to_csv("dataset/combined/items.csv", index=False)

print("DONE:", len(df))