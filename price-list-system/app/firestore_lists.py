from app.firestore_config import db

def get_active_lists():
    docs = (
        db.collection("lists")
        .where("active", "==", True)
        .order_by("sort_order")
        .stream()
    )

    return [doc.to_dict() for doc in docs]


def get_active_pricing_rules():
    docs = (
        db.collection("pricing_rules")
        .where("active", "==", True)
        .order_by("sort_order")
        .stream()
    )

    return [doc.to_dict() for doc in docs]


def build_lists_with_order_sizes():
    lists = get_active_lists()
    rules = get_active_pricing_rules()

    rules_by_list = {}
    for rule in rules:
        list_code = rule.get("list_code")

        if not list_code:
            continue

        if list_code not in rules_by_list:
            rules_by_list[list_code] = []

        rules_by_list[list_code].append({
            "label": rule["order_size_label"],
            "code": rule["order_size_code"],
            "profit_below_50": rule["profit_below_50"],
            "profit_50_or_more": rule["profit_50_or_more"],
            "sort_order": rule.get("sort_order", 0),
        })

    result = []
    for item in lists:
        list_code = item["code"]
        order_sizes = sorted(
            rules_by_list.get(list_code, []),
            key=lambda x: x.get("sort_order", 0)
        )

        result.append({
            "name": item["name"],
            "code": item["code"],
            "file_name": item["file_name"],
            "view_id": item["view_id"],
            "order_sizes": [
                {
                    "label": size["label"],
                    "code": size["code"],
                    "profit_below_50": size["profit_below_50"],
                    "profit_50_or_more": size["profit_50_or_more"],
                }
                for size in order_sizes
                if size.get("code")
            ]
        })

    return result

def create_list(data: dict):
    doc_ref = db.collection("lists").document()
    doc_ref.set(data)

def create_pricing_rule(data: dict):
    doc_id = f"{data['list_code']}_{data['order_size_code']}"
    doc_ref = db.collection("pricing_rules").document(doc_id)
    doc_ref.set(data)

def get_all_lists():
    docs = db.collection("lists").stream()
    items = [doc.to_dict() for doc in docs]
    items.sort(key=lambda x: x.get("sort_order", 0))
    return items

def get_all_pricing_rules():
    docs = db.collection("pricing_rules").stream()
    items = [doc.to_dict() for doc in docs]
    items.sort(key=lambda x: (x.get("lists_code", ""), x.get("sort_order", 0)))
    return items

def update_list(code: str, data: dict):
    docs = db.collection("lists").where("code", "==", code).limit(1).stream()
    doc = next(docs, None)

    if not doc:
        raise Exception(f"No se encontró una lista con el código '{code}'")

    db.collection("lists").document(doc.id).update(data)

def update_pricing_rule(list_code: str, order_size_code: str, data: dict):
    docs = (
        db.collection("pricing_rules")
        .where("list_code", "==", list_code)
        .where("order_size_code", "==", order_size_code)
        .limit(1)
        .stream()
    )
    doc = next(docs, None)

    if not doc:
        raise Exception(f"No se encontró una regla de precios para la lista '{list_code}' y el tamaño de orden '{order_size_code}'")

    db.collection("pricing_rules").document(doc.id).update(data)

def delete_list(code: str):
    docs = db.collection("lists").where("code", "==", code).limit(1).stream()
    doc = next(docs, None)

    if not doc:
        raise Exception(f"No existe una lista con code {code}")

    db.collection("lists").document(doc.id).delete()

def delete_pricing_rule(list_code: str, order_size_code: str):
    docs = (
        db.collection("pricing_rules")
        .where("list_code", "==", list_code)
        .where("order_size_code", "==", order_size_code)
        .limit(1)
        .stream()
    )
    doc = next(docs, None)

    if not doc:
        raise Exception(f"No existe una pricing rule para {list_code} / {order_size_code}")

    db.collection("pricing_rules").document(doc.id).delete()