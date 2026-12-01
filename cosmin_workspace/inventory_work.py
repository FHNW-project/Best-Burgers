import csv
from pathlib import Path
import matplotlib.pyplot as plt

inventory_count = {}

#paths
ingredients_path = Path("csv lists") /"ingredients.csv"
preset_burger_path = Path("csv lists") / "preset_burgers.csv"
sides_path = Path("csv lists") /"sides.csv"
drinks_path = Path("csv lists") /"drinks.csv"
saved_orders_path = Path("data/orders")


def find_catalog_name(order_text, catalog_path):
    best_match = ""
    with open(catalog_path, mode="r", encoding="utf-8") as catalog_file:
        catalog_reader = csv.DictReader(catalog_file)
        for catalog_row in catalog_reader:
            catalog_name = catalog_row["name"]
            if order_text.startswith(catalog_name) and len(catalog_name) > len(best_match):
                best_match = catalog_name
    return best_match

def inventory_report():

#open ingredients file first
# check the ingredients contained by burgers and save them by ID.
    ingredient_id = {}
    with open (ingredients_path, mode= "r", encoding= "utf-8") as ingredient_file:
        ingredient_reader = csv.DictReader(ingredient_file)
        for one_ingredient in ingredient_reader:
            ingredient_name = one_ingredient["name"]
            inventory_count[ingredient_name] = 0
            ingredient_id[one_ingredient["id"]] = ingredient_name

#check sides file and save by name
    with open (sides_path, mode= "r", encoding= "utf-8") as sides_file:
        sides_reader = csv.DictReader(sides_file)
        for one_sides in sides_reader:
            sides_name = one_sides["name"]
            inventory_count[sides_name] = 0

#check drinks file and save by name
    with open (drinks_path, mode= "r", encoding= "utf-8") as drinks_file:
        drinks_reader = csv.DictReader(drinks_file)
        for one_drinks in drinks_reader:
            drinks_name = one_drinks["name"]
            inventory_count[drinks_name] = 0

#check preset burgers by name, and read ingredients IDs by the name.
    preset_burger_ingredients = {}
    with open(preset_burger_path, mode="r", encoding="utf-8") as preset_file:
        preset_reader = csv.DictReader(preset_file)
        for one_preset in preset_reader:
            preset_ingredient_names = []
            for one_ingredient_id in one_preset["ingredient_ids"].split(";"):
                preset_ingredient_names.append(ingredient_id[one_ingredient_id])
            preset_burger_ingredients[one_preset["name"]] = preset_ingredient_names

    for order_file in saved_orders_path.glob("*csv"):
        with open(order_file, mode= "r", encoding= "utf-8") as orders_file:
            order_reader = csv.DictReader(orders_file, delimiter=";")
            for one_order in order_reader:
                item_name = one_order["item_name"]
                item_ingredients = one_order["ingredients"]
                item_category = one_order["category"]
                if item_ingredients:
                    for ingredients in item_ingredients.split(", "):
                        inventory_count[ingredients] = inventory_count[ingredients] + 1
                elif item_category == "burger":
                    for ingredient_name in preset_burger_ingredients[item_name]:
                        inventory_count[ingredient_name] = inventory_count[ingredient_name] + 1
                elif item_category == "side":
                    side_size = one_order["size"]
                    side_name = item_name.removesuffix(f" ({side_size})")
                    inventory_count[side_name] = inventory_count[side_name] + 1
                elif item_category == "drink":
                    drink_name = find_catalog_name(item_name, drinks_path)
                    if drink_name:
                        inventory_count[drink_name] = inventory_count[drink_name] + 1
                if item_category == "menu":
                    clean_text = item_name.removeprefix("Menu: ")
                    components = clean_text.split(" + ")
                    menu_burger_name, menu_side_name, menu_drink_name = components
                    if not item_ingredients:
                        for menu_ingredient_name in preset_burger_ingredients[menu_burger_name]:
                            inventory_count[menu_ingredient_name] = inventory_count[menu_ingredient_name] + 1
                    inventory_count[menu_side_name] = inventory_count[menu_side_name] + 1
                    menu_drink_catalog_name = find_catalog_name(menu_drink_name, drinks_path)
                    if menu_drink_catalog_name:
                        inventory_count[menu_drink_catalog_name] = inventory_count[menu_drink_catalog_name] + 1
                        
    item_names = list(inventory_count.keys())
    used_items = list(inventory_count.values())

    starting_stock = [1000] * len(item_names)
    plt.figure(figsize=(12, 14))
    plt.barh(item_names, starting_stock, label="Stock available")
    plt.barh(item_names, used_items, label="Used items")
    plt.title("Inventory")
    plt.xlabel("Units")
    plt.legend()
    plt.tight_layout()
    plt.show()
