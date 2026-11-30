import sys
import csv
from pathlib import Path
import filippo_workspace

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))
LINE = "="*50

ordering_menu = {
    "1": "Order a Custom made Burger",
    "2": "Order a Preset Burger",
    "3": "Go directly to Sides",
    "4": "Go directly to Drinks"
}


def ask_yes_no(question):
    answer= input(f"{question}1. Yes\n2. No\n\n").strip().lower()
    while answer not in ("yes", "ye", "y", "1", "no", "n", "2"):
        print("")
        print("Invalid choice, please answer yes or no.")
        answer= input(question).strip().lower()
    return answer in ("yes", "ye", "y", "1")

def order_recap(order):
    for number, item in enumerate(order, start=1):
     if item["type"] == "menu":
          print(f"{number}. Menu {item['size']} - CHF {item['price']:.2f} ")
          print(f"   Burger: {item['burger']["name"]}")
          print(f"   Side: {item['side']['name']}")
          print(f"   Drink: {item['drink']['name']}")
     else:
          print(f"{number}. {item['name']} - CHF {item['price']:.2f}")
          if "ingredients" in item:
               print(f"   Ingredients: {', '.join(item['ingredients'])}")
     print(f"   Nutrition: {filippo_workspace.menu_def.nutrition_text(item['nutritional_value'])}")
    total = sum(item["price"] for item in order)
    total_nutrition = filippo_workspace.menu_def.add_nutrition(*[item["nutritional_value"] for item in order])
    print(f"Total nutrition: {filippo_workspace.menu_def.nutrition_text(total_nutrition)}")
    print(f"Total: CHF {total:.2f}")
    order_confirmation = ask_yes_no(f"\nDo you confirm your order?\n")
    print(f"\n{LINE}\n")
    return order_confirmation