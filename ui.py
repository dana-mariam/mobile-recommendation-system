import tkinter as tk
import pandas as pd

# تحميل النتائج
df = pd.read_csv("recommendations.csv")

def recommend():
    user = entry.get().strip()
    result.delete(0, tk.END)

    if not user.isdigit():
        result.insert(tk.END, "⚠ Enter valid User ID")
        return

    user = int(user)

    items = df[df['user_id'] == user]['item_name'].tolist()

    if not items:
        result.insert(tk.END, "❌ No recommendations found")
        return

    for i, item in enumerate(items, 1):
        result.insert(tk.END, f"{i}. {item}")

# واجهة جميلة
root = tk.Tk()
root.title("Smart Recommendation System")
root.geometry("400x400")
root.configure(bg="#ecf0f1")

tk.Label(root, text="🎯 Recommendation System",
         font=("Arial", 16, "bold"),
         bg="#ecf0f1").pack(pady=10)

tk.Label(root, text="Enter User ID",
         font=("Arial", 12),
         bg="#ecf0f1").pack()

entry = tk.Entry(root, font=("Arial", 12), justify="center")
entry.pack(pady=5)

tk.Button(root, text="Recommend",
          bg="#3498db", fg="white",
          command=recommend).pack(pady=10)

result = tk.Listbox(root, width=40, height=12)
result.pack(pady=10)

root.mainloop()