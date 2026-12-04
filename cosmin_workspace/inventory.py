import csv
from collections import Counter
import matplotlib.pyplot as plt

LINE = "="*50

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

def add_stock():
    items = list(registry.values())
    for number, item in enumerate(items, start = 1):
        print(f"{number}. {item["name"]} - in stock: {item["quantity"]}")

    choice = input(f"\nEnter the number of the item:\n").strip()
    while not choice.isdecimal() or int(choice) < 1 or int(choice) > len(items):
        print(f"\nInvalid choice, please enter a number from the list.")
        choice = input("\nEnter the number of the item:\n").strip()
    #python sees the list starting at 0 but the customer sees it starting at 1, so to have the right choice we need to remove 1
    item = items[int(choice) - 1]

    amount= input(f"\nHow many units of {item["name"]} do you want to add?\n").strip()
    while not amount.isdecimal() or int(amount) < 1:
        print(f"\nInvalid quantity, please enter a whole number bigger than 0.")
        amount= input(f"\nHow many units of {item["name"]} do you want to add?\n").strip()

    item["quantity"] = item["quantity"]+ int(amount)
    save()
    print(f"\nDone. {item["name"]} now has {item["quantity"]} units.")
    print(f"{LINE}\n")


#barplots
def show_inventory_plot():
    item_rows = sorted(registry.values(), key=lambda row: row["quantity"])
    item_names = [row["name"] for row in item_rows]
    remaining_units = [row["quantity"] for row in item_rows]
    positions = list(range(len(item_names)))

    plt.figure(figsize=(12, max(8, len(item_names) * 0.35)))
    plt.barh(positions, remaining_units, label="Remaining stock")
    plt.axvline(x=100, color="red", linestyle="--", label="Reference: 100")
    plt.yticks(positions, item_names)

    for position, quantity in zip(positions, remaining_units):
        plt.text(quantity + 5, position, str(quantity), va="center")

    plt.xlabel("Quantity")
    plt.title("Remaining stock by item")
    plt.legend()
    plt.subplots_adjust(left=0.28)
    plt.show()
