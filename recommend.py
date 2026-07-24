import numpy as np
import pandas as pd
from recbole.quick_start import load_data_and_model

# تحميل المودل
config, model, dataset, train_data, valid_data, test_data = load_data_and_model(
    model_file='saved/ItemKNN-Apr-23-2026_19-37-13.pth'
)

# تحميل أسماء العناصر
try:
    items_df = pd.read_csv("dataset/combined/items.csv")
    item_map = dict(zip(items_df.item_id.astype(int), items_df.item_name))
except:
    item_map = {}

def get_recommendations(user_id, topk=10):
    try:
        # تحويل user_id
        uid = dataset.token2id(dataset.uid_field, str(user_id))

        # الحصول على السكور
        scores = model.full_sort_predict(uid)
        scores = scores.cpu().detach().numpy()

        # أفضل العناصر
        top_items = np.argsort(scores)[-topk:][::-1]

        results = []
        for i in top_items:
            try:
                item_token = dataset.id2token(dataset.iid_field, i)

                if isinstance(item_token, list):
                    item_id = int(item_token[0])
                else:
                    item_id = int(item_token)

                name = item_map.get(item_id, f"Product {item_id}")
                results.append(name)

            except:
                results.append(f"Product {i}")

        return results

    except Exception as e:
        import traceback
        print("🔥 FULL ERROR:")
        traceback.print_exc()
        return ["Error happened"]