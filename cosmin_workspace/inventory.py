import csv
from collections import Counter

registry = {}   # id -> item dictionary (the same objects the menus use)
files = {}      # filename -> list of rows, used to write the CSV back

def register(filename, rows):
    files[filename] = rows
    for row in rows:
        registry[row["id"]] = row

def needed(order):

    """How many units of each id the order uses."""
    counts = Counter()
    for item in order:
        counts.update(item["ids"])
    return counts

def missing(order):

    """Names of the products whose stock is not enough for this order."""
    return [registry[i]["name"] for i, n in needed(order).items()
            if registry[i]["quantity"] < n]

def consume(order):
    for i, n in needed(order).items():
        registry[i]["quantity"] -= n

def save():

    for filename, rows in files.items():
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
