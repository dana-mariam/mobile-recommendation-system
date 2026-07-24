import pandas as pd

# قراءة البيانات
df = pd.read_csv("ml-100k/u.data", sep="\t", header=None)

# تسمية الأعمدة
df.columns = ['user_id', 'item_id', 'rating', 'timestamp']

# حفظ بصيغة RecBole
df.to_csv("dataset/movies/movies.inter", sep="\t", index=False)

print("Done!")