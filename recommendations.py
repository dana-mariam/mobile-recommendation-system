import pandas as pd

df = pd.read_csv("data.csv")

# similarity rules (توصيات مشابهة)
similar = {
    "Phone": ["Phone Case", "Charger", "Headphones"],
    "Laptop": ["Mouse", "Keyboard", "Laptop Bag"],
    "Camera": ["Tripod", "SD Card", "Camera Bag"],
    "Tablet": ["Stylus", "Tablet Case", "Screen Protector"],
    "Smart Watch": ["Fitness Band", "Wireless Earbuds"]
}

def get_history(user):
    user_data = df[df["user_id"] == int(user)]
    return user_data["item_name"].tolist()

def get_recommendations(user):
    history = get_history(user)
    recs = []

    for item in history:
        if item in similar:
            recs.extend(similar[item])

    # إزالة التكرار
    recs = list(set(recs))

    return recs[:10]