import sys
import csv
from pathlib import Path
from cosmin_workspace import inventory

##### USER INTERFACE ELEMENTS #####
LINE = "="*50
##### USER INTERFACE ELEMENTS #####

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

#formatting the line of the drinks and append it to drinks
def load_drinks(filename="csv lists/drinks.csv"):
    drinks = []
    with open(filename, newline="", encoding="utf=8") as f:
        for row in csv.DictReader(f):
            row["price"]= float(row["price"])
            row["calories"]= int(row["calories"])
            row["quantity"] = int(row["quantity"])
            drinks.append(row)
    return drinks

drinks = load_drinks()
inventory.register("csv lists/drinks.csv", drinks)
#creating the drinks menu and giving a sequence number to the drinks
def drinks_menu_for():
    return{str(number): item for number, item in enumerate(drinks, start=1)}
drinks_menu = drinks_menu_for()

#def ordering drinks
def drinks_function(price_factor = 1.0, nutrition_factor = 1.0):
    #beginning drinks order
    print("Which of the following drink do you want?")
    print("")
    #printing the list of the available drinks
    for number,item in drinks_menu.items():
        real_price = item["price"]*price_factor
        real_calories = item["calories"]*nutrition_factor
        status = "" if item["quantity"] > 0 else " - SOLD OUT"
        print (f"{number}. {item["name"]} - CHF {real_price:,.2f} - {real_calories} Kcal - Allergens: {item["allergens"]} {status}")
    #choice of the desired drinks
    print("")
    drinks_choice= input(f"Enter the number of the desired Drink:\n").strip()
    print(f"\n{LINE}")
    while drinks_choice not in drinks_menu or drinks_menu[drinks_choice]["quantity"] <= 0:
        print("")
        print("Invalid choice, be aware that only the digits in the list can be enter.")
        drinks_choice=input(f"Enter the number of the desired Drink:\n").strip()
        print(f"\n{LINE}")

    chosen= drinks_menu[drinks_choice]
    print(f"Perfect, you choose {chosen["name"]}.")
    print(f"{LINE}\n")
    return {
        "type": "drink",
        "name": chosen["name"], 
        "price": chosen["price"],
        "ids": [chosen["id"]],
        "nutritional_value": {
            "calories": float(chosen["calories"]), 
            "fat": float(chosen["fat"]), 
            "sugar": float(chosen["sugar"]), 
            "protein": float(chosen["protein"]), 
            "fiber": float(chosen["fiber"])
        },  
    }
