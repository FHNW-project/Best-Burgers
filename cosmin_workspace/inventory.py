import csv
from collections import Counter
import matplotlib.pyplot as plt


registry = {}   # id -> item dictionary (the same objects the menus use)
files = {}      # filename -> list of rows, used to write the CSV back
used_counts = Counter()

def register(filename, rows):
    files[filename] = rows
    for row in rows:
        registry[row["id"]] = row

def needed(order):
    #How many units of each id the order uses.
    counts = Counter()
    for item in order:
        counts.update(item["ids"])
    return counts

def missing(order):
    #Names of the products whose stock is not enough for this order.
    return [registry[i]["name"] for i, n in needed(order).items()
            if registry[i]["quantity"] < n]

def consume(order):
    for i, n in needed(order).items():
        used_counts.update(needed(order))
        registry[i]["quantity"] -= n

def save():
    for filename, rows in files.items():
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
            
item_names = list(inventory_count.keys())
used_items = list(inventory_count.values())

def sold_out(ids):
    #Names of the products in this list of ids that have no stock left.
    return [registry[i]["name"] for i in ids if registry[i]["quantity"]] <= 0

#matplotlib
item_names = [registry[item_id]["name"] for item_id in used_counts]
used_units = list(used_counts.values())

plt.bar(item_names, used_units)
plt.ylabel("Items used")
plt.tight_layout()
plt.show()