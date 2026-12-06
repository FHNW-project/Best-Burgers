import filippo_workspace
from cosmin_workspace import inventory
import pricing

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
        answer= input(f"{question}1. Yes\n2. No\n\n").strip().lower()
    return answer in ("yes", "ye", "y", "1")


def order_allergens(order):
    found = []
    for item in order:
        for item_id in item["ids"]:
            allergens = inventory.registry[item_id]["allergens"].split(";")
            for allergen in allergens:
                if allergen != "none" and allergen not in found:
                    found.append(allergen)
    if not found:
        return "none"
    return ", ".join(found) 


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
    print(f"Allergens: {order_allergens(order)}")
    print(f"Total: CHF {total:.2f}")
    print(f"\n{pricing.subtotal_prompt(order)}")
    order_confirmation = ask_yes_no(f"\nDo you confirm your order?\n")
    print(f"\n{LINE}\n")
    return order_confirmation