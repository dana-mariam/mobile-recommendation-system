import numpy as np
import pandas as pd
import torch
from recbole.quick_start import load_data_and_model

# ===== تحميل المودل =====
config, model, dataset, train_data, valid_data, test_data = load_data_and_model(
    model_file='saved/ItemKNN-Apr-29-2026_12-31-05.pth'
)

# ===== قراءة البيانات =====
items_df = pd.read_csv("dataset/combined/items.csv")
inter = pd.read_csv("dataset/combined/combined.inter", sep="\t")

items_df["item_id"] = items_df["item_id"].astype(str)

# mapping
item_map = dict(zip(items_df["item_id"], items_df["item_name"]))

u_col = 'user_id:token'
i_col = 'item_id:token'

users = inter[u_col].astype(str).unique()

rows = []

for u in users:
    try:
        # 🔥 جلب user id من المودل
        try:
            uid = dataset.token2id(dataset.uid_field, str(u))
        except:
            continue

        # 🔥 إنشاء interaction نظيف
        interaction = dataset.inter_feat[:1].to(model.device)
        interaction[dataset.uid_field] = torch.tensor([uid]).to(model.device)

        scores = model.full_sort_predict(interaction)

        # 🔥 حل مشكلة int vs tensor
        try:
            scores = scores.cpu().detach().numpy().flatten()
        except:
            continue

        # ===== العناصر اللي شافها المستخدم =====
        seen = set(
            inter[inter[u_col].astype(str) == str(u)][i_col].astype(str)
        )

        idx = np.argsort(scores)[::-1]

        recs = []

        for j in idx:
            tok = dataset.id2token(dataset.iid_field, int(j))

            # 🔥 fix token
            if isinstance(tok, list):
                item_id = str(tok[0])
            else:
                item_id = str(tok)

            if item_id in seen:
                continue

            name = item_map.get(item_id)
            if name:
                recs.append(name)

            if len(recs) == 10:
                break

        if len(recs) > 0:
            for name in recs:
                rows.append([str(u), name])

    except Exception as e:
        print("Error for user:", u, e)
        continue

# ===== حفظ =====
df = pd.DataFrame(rows, columns=["user_id", "item_name"])
df.to_csv("recommendations.csv", index=False)

print("DONE:", len(df), "rows")