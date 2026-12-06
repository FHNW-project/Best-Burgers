import csv
import time
from datetime import datetime
from pathlib import Path
import pricing
from filippo_workspace.menu_def import add_nutrition, nutrition_text
from filippo_workspace.extradef import order_allergens, ask_yes_no

##### USER INTERFACE ELEMENTS #####
LINE = "="*50
SPACE = " "*50
SEP = "\n" + LINE + "\n"
##### USER INTERFACE ELEMENTS #####

# HERE ARE ALL THE VARIABLES PREPARED FOR THE SAVE_ORDER LOOP.

# HERE IS WHERE THE INVOICES WILL BE SAVED AS .CSV
ORDERS_FOLDER = Path(__file__).resolve().parent / "data" / "orders"

# EXTRA DETAILS FROM THE SHOP, FOR REALISM ONLY
STORE = "Best Burgers"
REGISTER = "1"
CASHIER = "Self-service"

# .CSV file column separator
DELIMITER = ";"

# HERE WE ASSIGN or change THE VAT FOR PRODUCT CATEGORIES (from .CSV) 
VAT_RATES = {
    "burger": pricing.VAT_REDUCED,
    "menu": pricing.VAT_REDUCED,
    "side": pricing.VAT_REDUCED,    
    "drink": pricing.VAT_REDUCED,
}

# HERE IS THE SETUP FOR THE .CSV FILE (removed the item_id after item_no)
CSV_COLUMNS = [
    # order details (number and date are the most important)
    "order_number", "store", "register", "cashier", "date", "time", "customer",
    # item details (one item per row, item_no is the row number)
    "item_no", "item_name", "category", "size", "unit_price", "vat_rate", "ingredients",
    # financial details / order totals (the same on every row, only count from first row)
    "discount_rate", "subtotal", "discount", "total", "vat_amount", "payment_method", "rating",
]


# THIS CREATES AND RETURNS THE ORDER NUMBER FROM CURRENT DATE+TIME (Ex: order_20261122-160512)
def create_order_number(now):
    return f"order_{now:%Y%m%d-%H%M%S}" #order_year+month_day-hour+minute+second

# THIS CREATES A SHORT 3-DIGIT PICKUP NUMBER FOR THE CUSTOMER (Ex: 027) COUNTS INVOICES AND ADDS 1 !!!
def create_pickup_number(folder):
    existing_orders = len(list(Path(folder).glob("order_*.csv")))
    return f"{existing_orders % 999 + 1:03d}"


# THIS RETURNS THE ITEM TYPE/CATEGORY 
def item_category(item):
    return item["type"].lower()


# THIS RETURNS THE NAME FOR EVERY ITEM IN ORDER
def item_name(item):
    if item_category(item) == "menu":
        return f"Menu: {item['burger']['name']} + {item['side']['name']} + {item['drink']['name']}"
    return item["name"]


# THIS RETURNS THE INGREDIENS OF CUSTOM_BURGER, OR JUST A BURGER
def item_ingredients(item):
    if item_category(item) == "menu":
        return item_ingredients(item["burger"])
    return ", ".join(item.get("ingredients", []))


# THIS RETURNS THE VAT OF ONE ITEM, ON THE PRICE ACTUALLY PAID (after discount)
def item_vat(item, discount_rate=0.0):
    vat_rate = VAT_RATES[item_category(item)]
    paid_price = item["price"] * (1 - discount_rate)
    return round(paid_price * vat_rate / (1 + vat_rate), 2)


# THIS CALCULATES THE ORDER TOTAL COST + VAT
def calculate_totals(order, discount_rate):
    subtotal = round(sum(item["price"] for item in order), 2)
    discount = round(subtotal * discount_rate, 2)
    total = round(subtotal - discount, 2)

    # VAT total = sum of the VAT column on the receipt
    vat_amount = round(sum(item_vat(item, discount_rate) for item in order), 2)
    return {
        "subtotal": subtotal,
        "discount": discount,
        "total": total,
        "vat_amount": vat_amount,
    }
# CALCULATE THE FINAL COST - DISCOUNT (INCLUDING THE CALCULATED VAT)
def total_vat_final(order, discount_rate=0.0):
    totals = calculate_totals(order, discount_rate)
    print(f"Total to be payed: CHF {totals['total']:.2f} (incl. {pricing.VAT_REDUCED:.1%} VAT: CHF {totals['vat_amount']:.2f})")
    return totals

# ASKS FOR A STUDENT ID AND RETURNS THE DISCOUNT RATE (0.0 IF NO DISCOUNT)
def student_discount():
    if not ask_yes_no("Are you a student?\n"):
        return 0.0
    print(SEP)
    if input("Please type your Student ID (Hint: 1234): ").strip() == pricing.STUDENT_ID:
        print(SPACE)
        print(f"The Student ID is valid: {pricing.STUDENT_DISCOUNT:.0%} discount applied.")
        return pricing.STUDENT_DISCOUNT
    print(SPACE)
    print("The Student ID is invalid: discount declined.")
    return 0.0


# ASKS FOR THE PAYMENT METHOD, SHOWS THE PAYMENT ANIMATION AND RETURNS THE METHOD
PAYMENT_METHODS = {"1": "Cash", "2": "Card", "3": "TWINT"}

def payment_confirmation():
    question = "Choose your payment method:\n1. Cash\n2. Card\n3. TWINT\n\n"
    payment = input(question).strip()
    while payment not in PAYMENT_METHODS:
        print(SEP)
        print("Invalid choice, please enter 1, 2 or 3.")
        print(SEP)
        payment = input(question).strip()
    payment_method = PAYMENT_METHODS[payment]
    print(SEP)

    print(f"{payment_method} payment initiated\n", end="", flush=True)
    for _ in range(8):
        time.sleep(0.1)
        print("...", end="", flush=True)

    time.sleep(1)
    print(SPACE)
    print(f"\nProcessing {payment_method} payment\n", end="", flush=True)
    for _ in range(10):
        time.sleep(0.1)
        print(".....", end="", flush=True)

    time.sleep(1)
    print(SPACE)
    print(f"\n{payment_method} payment confirmed!")
    print(SEP)
    return payment_method

# THIS SETS UP THE FILE: calls the variables from above
# SAVES THEM IN THE ROWS OF THE .CSV, LOCATED IN ORDERS_FOLDER
# RETURNS THE ORDER NR AND PATH
def save_order(customer_name, order, discount_rate=0.0, rating="", payment_method="", folder=ORDERS_FOLDER):
    now = datetime.now()
    order_number = create_order_number(now)
    totals = calculate_totals(order, discount_rate)

    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    pickup_number = create_pickup_number(folder)
    file_path = folder / f"{order_number}.csv"

# NOW THE LOOP BEGINS:
    with open(file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS, delimiter=DELIMITER)
        writer.writeheader()
        for number, item in enumerate(order, start=1):
            writer.writerow({
                "order_number": order_number,
                "store": STORE,
                "register": REGISTER,
                "cashier": CASHIER,
                "date": f"{now:%Y-%m-%d}",
                "time": f"{now:%H:%M:%S}",
                "customer": customer_name,
                "item_no": number,
                "item_name": item_name(item),
                "category": item_category(item),
                "size": item.get("size", ""),
                "unit_price": f"{item['price']:.2f}",
                "vat_rate": VAT_RATES[item_category(item)],
                "ingredients": item_ingredients(item),
                "discount_rate": discount_rate,
                "subtotal": f"{totals['subtotal']:.2f}",
                "discount": f"{totals['discount']:.2f}",
                "total": f"{totals['total']:.2f}",
                "vat_amount": f"{totals['vat_amount']:.2f}",
                "payment_method": payment_method,
                "rating": rating,
            })

    return order_number, pickup_number, file_path


# ================================================================================ #

# HERE COMES THE PRINTED RECEIPT 

WIDTH = 50

def print_receipt(customer_name, order, order_number, pickup_number, discount_rate=0.0, payment_method=""):
    # PRINTING ANIMATION
    print(SEP)
    print("Printing the receipt with your pickup number\n", end="", flush=True)
    for _ in range(10):
        time.sleep(0.1)
        print(".....", end="", flush=True)
    print(SPACE)

    totals = calculate_totals(order, discount_rate)
    nutrition = add_nutrition(*[item["nutritional_value"] for item in order])
    allergens = order_allergens(order)
    line = "-" * WIDTH
    date = datetime.strptime(order_number, "order_%Y%m%d-%H%M%S")

    receipt = ["=" * WIDTH]
   
    for text in (SPACE, STORE.upper(), "Musterstrasse 1, 4600 Olten", "CHE-123.456.789 MWST", SPACE):
        receipt.append(text.center(WIDTH))
   
    receipt += [line,
                SPACE,          
                "Your pickup number".center(WIDTH),
                f"- {pickup_number} -".center(WIDTH),
                SPACE]

    receipt += [line,
                SPACE,
                f"Customer : {customer_name}",
                f"Cashier  : {CASHIER}",
                f"Date     : {date:%d.%m.%Y %H:%M}",
                f"Payment  : {payment_method}",
                f"Invoice  : {order_number}",
                SPACE,
                line,
                f"\n{'No':<3}{'Item':<20}{'Size':<7}{'Price':>7}{'Rate':>6}{'VAT':>7}\n"]
    
    # ITEMS
    for number, item in enumerate(order, start=1):
        size = item.get("size", "")
        name = "Menu" if item_category(item) == "menu" else item["name"].replace(f" ({size})", "")
        rate = VAT_RATES[item_category(item)]        
        vat = item_vat(item, discount_rate)
        receipt.append(f"{number:<3}{name[:19]:<20}{size:<7}{item['price']:>7.2f}{rate:>6.1%}{vat:>7.2f}\n")
        if item_category(item) == "menu":
            contents = f"{item['burger']['name']} + {item['side']['name']} + {item['drink']['name']}"
            receipt.append(f"   {contents[:WIDTH - 3]}\n")

    # TOTALS
    receipt += [line, f"{'Subtotal (incl. VAT)':<38}CHF{totals['subtotal']:>9.2f}"]
    if discount_rate:
        label = f"Student discount {discount_rate:.0%}"
        receipt.append(f"{label:<38}CHF{-totals['discount']:>9.2f}")

    receipt += [line,
                f"{'TOTAL (incl. VAT)':<38}CHF{totals['total']:>9.2f}",
                line,
                f"{'VAT included':<38}CHF{totals['vat_amount']:>9.2f}",
                line,
                "\nNutritional values (whole order):\n"]

    # NUTRITION + ALLERGENS
    for value in nutrition_text(nutrition).split(" - "):
        receipt.append(f"{value}")
    receipt.append(SPACE)
    receipt.append(line)
    if allergens == "none":
        receipt.append("\nYour order contains no allergens.\n")
    else:
        receipt.append("\nTake care, your order contains allergens!")
        receipt.append(f"\nAllergens: {allergens}\n")

    # THANK YOU
    receipt += [line,                
                f"\nThank you, {customer_name}, see you the next time!\n".center(WIDTH),
                "=" * WIDTH]
    # PRINT THE RECEIPT
    print(SPACE)
    print("\n".join(receipt))
    print(SPACE * 5)
    time.sleep(5)