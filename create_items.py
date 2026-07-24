import pandas as pd

inter = pd.read_csv("dataset/combined/combined.inter", sep="\t")
df = pd.read_csv("recommendations.csv")

# IDs الحقيقية
unique_ids = inter["item_id:token"].astype(str).unique()

# أسماء (لو موجودة)
names = df["item_name"].drop_duplicates().reset_index(drop=True)

# دمجهم (مؤقت)
items = pd.DataFrame({
    "item_id": unique_ids[:len(names)],
    "item_name": names
})

items.to_csv("items.csv", index=False)

print("items.csv created")