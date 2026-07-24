import pandas as pd

# قراءة الملفات
df1 = pd.read_csv("dataset/electronics/electronics.inter", sep="\t")
df2 = pd.read_csv("dataset/movies/movies.inter", sep="\t")

# دمجهم
df = pd.concat([df1, df2])

# كتابة الهيدر الصحيح
with open("dataset/combined.inter", "w") as f:
    f.write("user_id:token\titem_id:token\trating:float\ttimestamp:float\n")

# إضافة البيانات
df.to_csv("dataset/combined.inter", sep="\t", index=False, mode="a", header=False)

print("Done! Combined dataset created.")