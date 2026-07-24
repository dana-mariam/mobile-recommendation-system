import pandas as pd

# اقرأ الملف (CSV)
df = pd.read_csv("20191226-reviews.csv")

# اختاري الأعمدة
df = df[['name', 'asin', 'rating', 'date']]

# غيري الأسماء
df.columns = ['user_id', 'item_id', 'rating', 'timestamp']

# احفظي كـ inter
df.to_csv("dataset/mobiles/mobiles.inter", sep="\t", index=False)