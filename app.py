from flask import Flask, render_template, request, session
import pandas as pd
import torch
from recbole.quick_start import load_data_and_model

app = Flask(__name__)
app.secret_key = "secret123"

# ===== تحميل الداتا =====
inter = pd.read_csv("dataset/combined/combined.inter", sep="\t")

# ===== تحميل المودل =====
config, model, dataset, train_data, valid_data, test_data = load_data_and_model(
    model_file='saved/ItemKNN-Apr-29-2026_12-31-05.pth'
)
model.eval()

# ===== الأعمدة =====
u_col = 'user_id:token'
i_col = 'item_id:token'

# ===== كل العناصر =====
all_items = inter[i_col].astype(str).unique().tolist()

# ===== صور =====
image_map = {
    "0528881469": "headphones.jfif",
    "0594451647": "mous.jfif",
    "0972683275": "keyboard.jfif",
}

@app.route("/", methods=["GET"])
def landing():
    return render_template("landing.html")

@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    global inter

    recs, history = [], []
    current_item = ""
    current_image = ""

    user = session.get("user_id")
    username = session.get("username", "User")

    if request.method == "POST":

        # ===== تسجيل المستخدم =====
        if request.form.get("user_id"):
            user = request.form.get("user_id")
            username = request.form.get("username") or "User"

            session["user_id"] = user
            session["username"] = username

        search_input = request.form.get("item_id")

        # ===== البحث =====
        if search_input and user:
            item_id = search_input.strip()

            if item_id not in all_items:
                item_id = all_items[0]  # fallback

            # حفظ interaction
            new_row = pd.DataFrame([[user, item_id]], columns=[u_col, i_col])
            inter = pd.concat([inter, new_row], ignore_index=True)

            current_item = item_id
            current_image = image_map.get(item_id, "default.jfif")

    # ===== history =====
    if user:
        user_rows = inter[inter[u_col].astype(str) == str(user)]
        history = user_rows[i_col].astype(str).tolist()

    # ====================================================
    # 🤖 1) توصيات من المودل
    # ====================================================
    model_recs = []

    if user:
        try:
            if str(user) in dataset.field2id_token[dataset.uid_field]:

                uid = dataset.token2id(dataset.uid_field, str(user))
                uid_tensor = torch.tensor([uid])

                scores = model.full_sort_predict({
                    dataset.uid_field: uid_tensor
                })

                topk = torch.topk(scores, 10)
                recommended_ids = topk.indices[0].tolist()

                for i in recommended_ids:
                    token = dataset.id2token(dataset.iid_field, i)
                    model_recs.append(str(token))

        except Exception as e:
            print("MODEL ERROR:", e)

    # ====================================================
    # 🔥 2) توصيات حسب المستخدمين المشابهين (REAL TIME)
    # ====================================================
    cf_recs = []

    if history:
        last_item = history[-1]

        similar_users = inter[inter[i_col] == last_item][u_col].unique()

        similar_items = inter[
            inter[u_col].isin(similar_users)
        ][i_col].astype(str).tolist()

        cf_recs = [item for item in similar_items if item not in history]

        # إزالة التكرار
        cf_recs = list(dict.fromkeys(cf_recs))[:10]

    # ====================================================
    # 🎯 دمج الاثنين
    # ====================================================
    recs = model_recs + cf_recs

    # حذف المكرر
    recs = list(dict.fromkeys(recs))

    # حذف اللي المستخدم شافهم
    recs = [r for r in recs if r not in history]

    # ====================================================
    # fallback
    # ====================================================
    if len(recs) == 0:
        if history:
            recs = history[::-1][:10]
        else:
            recs = ["Try searching something"]

    if len(recs) == 0:
        recs = ["No strong recommendations yet"]

    return render_template(
        "dashboard.html",
        recs=recs,
        history=history,
        username=username,
        current_item=current_item,
        current_image=current_image,
        image_map=image_map
    )

if __name__ == "__main__":
    app.run(debug=True)