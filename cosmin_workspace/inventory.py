import csv
from collections import Counter
import matplotlib.pyplot as plt

registry = {}   # id -> item dictionary (the same objects the menus use)
files = {}      # filename -> list of rows, used to write the CSV back
rows_by_id = {} # item ID -> every loaded copy of that row

def register(filename, rows):
    files[filename] = rows
    for row in rows:
        item_id = row["id"]
        if item_id not in registry:
            registry[item_id] = row
            rows_by_id[item_id] = []
        else:
            # Keep a newly loaded copy in sync with the registered row.
            row["quantity"] = registry[item_id]["quantity"]
            rows_by_id[item_id].append(row)


def needed(order):
    #How many units of each id the order uses.
    counts = Counter()
    for item in order:
        counts.update(item["ids"])
    return counts

def sold_out(ids):
    #Return names of items in this ID list with no stock left.
    return [
        registry[item_id]["name"]
        for item_id in ids
        if registry[item_id]["quantity"] <= 0
    ]

def missing(order):

    """Names of the products whose stock is not enough for this order."""
    return [
        registry[i]["name"] 
        for i, n in needed(order).items()
        if registry[i]["quantity"] < n
            ]

def consume(order):
    for item_id, amount_needed in needed(order).items():
        new_quantity = registry[item_id]["quantity"] - amount_needed
        registry[item_id]["quantity"] = new_quantity

        # Update every menu's copy of this row.
        for row in rows_by_id[item_id]:
            row["quantity"] = new_quantity


def save():

    for filename, rows in files.items():
        with open(filename, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

#barplots
def show_inventory_plot():
    item_rows = list(registry.values())
    item_names = [row["name"] for row in item_rows]
    remaining_units = [row["quantity"] for row in item_rows]
    reference_units = [100] * len(item_rows)
    positions = list(range(len(item_names)))

    plt.figure(figsize=(12, max(6, len(item_names) * 0.35)))
    plt.barh(
        [position - 0.2 for position in positions],
        reference_units,
        height=0.4,
        label="Reference: 100"
    )
    plt.barh(
        [position + 0.2 for position in positions],
        remaining_units,
        height=0.4,
        label="Remaining stock"
    )
    plt.yticks(positions, item_names)
    plt.xlabel("Quantity")
    plt.title("Remaining stock by item")
    plt.legend()
    plt.tight_layout()
    plt.show()
