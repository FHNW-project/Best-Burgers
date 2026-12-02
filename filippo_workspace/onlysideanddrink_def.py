import sys
import csv
from pathlib import Path
import filippo_workspace
from cosmin_workspace import inventory


BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))


def onlyside_function():
    size = filippo_workspace.menu_def.choose_size()
    side = filippo_workspace.sides_def.side_function(size["price_factor"], size["nutrition_factor"])
    return side_size(side, size)

def side_size(side, size):
    price = side["price"]*size["price_factor"]
    nutrition = filippo_workspace.menu_def.add_nutrition(
        filippo_workspace.menu_def.scale_nutrition(side["nutritional_value"], size["nutrition_factor"])
    )
    return{
        "type": "side",
        "name": f"{side["name"]} ({size["size"]})",
        "size": size["size"],
        "price": round(price, 2),
        "ids": side["ids"],
        "nutritional_value": {name: round(value, 1) for name, value in nutrition.items()},
    }


def onlydrink_function():
    size = filippo_workspace.menu_def.choose_size()
    drink = filippo_workspace.drinks_def.drinks_function(size["price_factor"], size["nutrition_factor"])
    return drink_size(drink, size)

def drink_size(drink, size):
    price = drink["price"]* size["price_factor"]
    nutrition = filippo_workspace.menu_def.add_nutrition(
        filippo_workspace.menu_def.scale_nutrition(drink["nutritional_value"], size ["nutrition_factor"])
    )
    return{
        "type": "drink",
        "name": f"{drink["name"]} ({size["size"]})",
        "size": size["size"],
        "price": round(price, 2),
        "ids": drink["ids"],
        "nutritional_value": {name: round(value, 1) for name, value in nutrition.items()},
    }