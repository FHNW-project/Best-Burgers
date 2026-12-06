# Best Burger KIOSK
### A project made by Group-H from FHNW BIT BASEL 26PT

## 💡 Idea (OLD ONE)
Our Idea stems from the desire to create the Best Burger to satisfy every type of dietary requirement. 

To do this, we’ve developed this program where customers can choose to build their own burger from scratch or select one of the options we’ve already created.

Customers can choose to pair the burger with a side dish and a drink to create a meal, or purchase just the burger. Once they have made their selection, they will see the nutritional information and price before proceeding to checkout.

## NEW 💡 IDEA - MAYBE USE THIS ONE?
Best Burger is a self-service ordering console for a take-away burger shop. Customers can build their own burger from scratch or choose a preset burger, and turn it into a menu with a side and a drink. They can also order just a side or a drink.

While ordering, customers see their subtotal, nutritional values and allergens. Students can get a discount. Customers pay by Cash, Card or TWINT and get a printed receipt with a pickup number. Every order is saved, so the owner can check sales, ratings and stock in an admin panel.

## 📝 Analysis

### 🤔 problem (OLD)
People who love burgers (who) experience long queues and waiting times (what) during the ordering process of a custom burger at the casheer (where), resulting in frustrated customers/employees and a higher risk of mistakes (why).

### 🤔 UPDATED PROBLEM
People who love burgers (who) wait in long queues and lose time (what) when they order a custom burger at the cashier (where). This leads to frustrated customers and staff, wrong orders, and no clear overview of prices, nutrition or allergens (why).

## 💡 Scenario
Best Burger solves the problem of frustrated customers and employees in a Take-Away Imbiss by allowing the user create their own custom burger in a console, by selecting from a defined list of ingredients, automatically showing the costs and the nutritional values, getting discounts, paying and generate an invoice with the order number, without waiting in line.

### UPDATED 💡 SCENARIO
Best Burger replaces the cashier with a console the customer uses on their own:

1. The customer enters their name and builds a custom burger, picks a preset burger, or orders only a side or drink.
2. After every step they see their subtotal (incl. VAT).
3. Before checkout they see a recap with all items, nutritional values and allergens, and can confirm, restart or cancel.
4. Students can enter their Student ID for a 15% discount. The final total with VAT is then shown.
5. The customer pays with Cash, Card or TWINT and can rate the order from 1 to 5.
6. The order is saved as a CSV file, and a receipt with a pickup number is printed. After 5 seconds the program is ready for the next customer.

The owner logs in with the name admin and a password. They can see sales, burger popularity, ratings, stock and previous orders, and add new stock.

### 👤 User Roles
| Role | Description |
|------|-------------|
| **Customer** | Orders burgers and wants to know what they have ordered, how much they need to pay and nutritional values of the order. |
| **Owner** | Runs the Burger shop, maintains the menu, keeps records of all sales and checks weekly reports. |

### 👤 UPDATED USER ROLES
Role      Description

Customer	    Orders burgers, menus, sides and drinks. Wants to know what they ordered,
                how much it costs (with VAT and discount), and the nutritional values and allergens. Pays, rates the order and gets a receipt with a pickup number.

Student 	    A customer who can enter a valid Student ID to get a 15% discount.

Owner (Admin)	Logs in with a password (3 attempts). Checks the weekly sales overview,
                burger popularity, customer ratings, stock and previous orders, and adds stock when ingredients run low.

## 👥 User stories:

#### US-1: Title @Filippo Paccagnella
- As a customer, I want to be able to customize a burger to satisfy my taste, allergies and dietary requirements. 

**Acceptance criteria:**
- The list of buns (with price and calories) will be displayed when the customer selects option 1 ("Create a Custom Burger") in the main menu. The customer then need to choose the numbner of the corrisponding Bun (ex: Press 1 for "Sesame Bun")
- The list of patties (with price and calories) will be displayed after the customer choose the buns, at that point the customer need to write the number of Patty that he wants (Ex: Press 2 for "Wagyu Patty"). At that point he could choose to add another patty or not.
- After the choice of the patty the list of cheese (with price and calories) will be displayed, and the customer need to indicate with one he wants (Ex: "Press 3 for Provolone"). After the first choice the customer could add extra cheese also of different type.
- After the customer the cheese the list of vegetables (with price and calories) will be displayed , and the customer need to indicate with one he wants (Ex: "Press 3 for Tomatoes"). After the first choice the customer could add extra vegetables also of different type.
- As the last thing the list of sauces (with price and calories) will be displayed, the customer will have the possibility to choose more than one sauce (Ex "Press 2 for Mayonaise").
- After the choice of the sauce a recap of all the ingredients will be shown to the customer with total calories and price.
---
#### US-2: Title @Filippo Paccagnella
- As a customer, I want to order a Preset burger to have a faster meal and try the chef's ideas. 

**Acceptance criteria:**
- The list of Preset Burger will be displayed when the customer selects option 2 ("Choose a preset Burger") in the main menu.
- The customer will have to press the number of the corresponding Preset Burger (Ex: "Press 2 for Swiss Burger")
- After the choice of the Preset burger the customer will have the possibility to see a recap with the nutritional value, prices and the product that he choose.
---
#### US-3: Title @Filippo Paccagnella
- As a customer, I want the possibility to order extras/sides and drinks to create a menu to get a full meal plan. 

**Acceptance criteria:**
- After the choice of Custom or Preset burger the customer need to choose if they want to make a menu or not.
- If the Customer choose "yes" the list of available Sides (with price and calories) will be shown to them.
- The customer need to "Press the corresponding number" to indicate which Sides they want and it will be added to their Menu.
- After they choice of the side they need to choose the drink. 
- The list of available drink (with price and calories) will be shown to them.
- The customer need to press the corresponding number to choose a drink and it will be added to their Menu plan.
- In any case they can also say no to the Menu and subsequently add only a Sides or a Drink.
- At the end of the selection for every situation there will be a Recap with all the products that the customer have choose, the price and the nutritional value.
---
#### US-4: Customer rating @Andrei Parnia
- As a customer, I want to rate my order after receiving the invoice, so that the owner knows how satisfied customers are.

**Acceptance criteria:**
- Given the invoice has been created, when it is printed on the screen, then the program asks “Rate your order from 1 to 5 (or press Enter to skip): “.
- Given the customer is asked for a rating, when they enter an integer between 1 and 5, then the rating is saved with the order number and the date in the file ratings.csv in the data folder.
- Given the customer is asked for a rating, when they press Enter without typing anything, then no rating is saved and the program continues.
- Given the rating was saved, when the program continues, then the message “Thank you for your rating!” is displayed.
---
#### US-5: Current subtotal @Andrei Oros
- As a customer, I want to see my subtotal (incl. VAT) while I order, so that I know how much I am spending.

**Acceptance criteria:**
- Given the basket has items, when the ordering menu is shown, then Your Subtotal is now: CHF xx.xx (incl. VAT) is shown above "Enter your selection".
- Given the customer added an item, when they are asked "Would you like to order something else?", then the updated subtotal is shown.
- Given the customer builds a custom burger, when they add ingredients, then the burger subtotal is shown.
- Given the basket is empty, then no subtotal is shown.
---
#### US-6: Nutritional values and allergens @Andrei Parnia
- As a customer, I want to know the  nutritional values and allergens of my selected products.

**Acceptance criteria:**
- *Given* different products or elements of a product have different nutritional values, **when** the customer orders a product or builds a burger, nutritional values will be calculated *then* the `calories`, `Fats`, `Sugars`, `Protein` and `Fibers` will be displayed on the screen.
- *Given* the customer is decided on a product, *when* it goes to payment, it will have displayed the final nutritional values, *then* the customer knows the total nutritional values and allergens (e.g. Allergens: gluten, milk)

---

#### US-7: Total, VAT and student discount @Andrei Oros
- As a customer, I want to see my final total with VAT and use my student status for a discount, so that I know exactly what I pay.

**Acceptance criteria:**
- Given the customer finished ordering, when the recap is shown, then all items, nutrition, allergens and the subtotal are listed, and they can confirm or restart/cancel.
- Given the order is confirmed, when they are asked "Are you a student?", then they answer yes or no.
- Given they answer yes, when they enter a valid Student ID, then 15% is taken off; if the ID is invalid, the discount is declined.
- Given the discount step is done, then the total is shown as Total to be payed: CHF xx.xx (incl. 2.6% VAT: CHF x.xx).

---

#### US-8: Payment method @Andrei Oros
- As a customer, I want to choose how I pay, so that I can use my preferred payment method.

**Acceptance criteria:**
- Given the total is shown, when the payment menu appears, then the customer can choose 1. Cash, 2. Card or 3. TWINT.
- Given the customer types anything else, then "Invalid choice" is shown and they are asked again.
- Given a valid choice, when the payment runs, then "payment initiated", "Processing" and "payment confirmed!" are shown.

---

#### US-9: Save the order to CSV @Andrei Oros
- As an owner, I want every paid order saved to a file, so that I can check old orders and sales later.

**Acceptance criteria:**
- Given the payment is confirmed, when the order is saved, then a file order_YYYYMMDD-HHMMSS.csv is created in data/orders/.
- Given the file is created, then each item is one row with name, category, size, price, VAT rate and ingredients.
- Given the file is created, then each row also has the date, time, customer, subtotal, discount, total, VAT amount, payment method and rating.

---

#### US-10: Printed receipt with pickup number @Andrei Oros
- As a customer, I want a receipt with a pickup number after paying, so that I can collect my order and keep a record.

**Acceptance criteria:**
- Given the order is saved, when the receipt is printed, then it shows the shop address, customer, date, payment method, invoice number and a 3-digit pickup number.
- Given the receipt is printed, then each item has its size, price, VAT rate and VAT amount, followed by subtotal, discount (if any), total and VAT included.
- Given the receipt is printed, then the nutritional values and allergens of the whole order are shown, followed by a thank-you message.
- Given the receipt is shown, when 5 seconds have passed, then the program goes back to "What is your name?".
---

#### US-11: Admin menu @Andrei Parnia
- As an owner, I want to have an admin panel, where I can check the previous orders, and get a weekly sales report so I can take data driven decisions on existing and new products.
**Acceptance criteria:**
- *Given* the owner needs to check the previous orders, *when* it access the `Admin` menu by entering the `Administrator` name at the greeting screen, *then* it will be able to access the admin panel with a password.
- Given the owner has accessed the Admin Panel when entering the right password, then it will be able to visualize the old orders. If the password is wrong, the program will display the error that the password is wrong, and return to the greeting menu.
- *Given* the owner needs to understand the sales, *when* accessing the `Admin` menu, *then* can see a weekly report with the total income of the week, total quantity of products sold in a week, and difference in income compared with the previous week.
- *Given* the owner needs to know the available stock, *when* accessing the `Admin` menu, *then* it can see the available stock of each product it has in the store.
- Given the owner has accessed the Admin Panel with the right password, when they open the weekly report, then the average rating of the week is shown with one decimal (e.g. “Average rating: 4.3”).
- Given no ratings exist for the week, when the owner opens the weekly report, then the message “No ratings yet” is displayed instead of the average.


## how it works
1. The program starts by asking for the customer's name. Then the customer chooses between a preset burger, a custom burger, or extras only.
    1.1. The owner will have a dedicated name that will open the admin side of the program.
    1.2. The owner can access the recipes or weekly sales reports

2. For preset burgers, the customer selects one of the available burgers and can add a menu with sides and a drink.

3. For custom burgers, the customer chooses the bun, patty, patty size, vegetables, and sauce. After that, they can add sides and a drink.

4. Before finishing, the program shows the total price and nutritional values. The customer can continue ordering, cancel the order, or choose a payment method. After the payment method is selected, the program generates a unique order number and saves the order details to a file.

### UPDATED HOW IT WORKS
1. Start: the program asks for a name. If the name is admin, the admin panel opens after the password (3 attempts). Any other name starts a customer order.
2. Ordering: the customer chooses a custom burger, a preset burger, only a side, or only a drink. A burger can become a menu (side + drink + size). The subtotal (incl. VAT) is shown after every step.
3. Recap: all items, nutritional values, allergens and the subtotal are shown. The customer confirms, restarts or cancels. The stock is checked here.
4. Discount and total: students can enter their Student ID for 15% off. Then the total with VAT is shown.
5. Payment: the customer chooses Cash, Card or TWINT, and the payment is confirmed.
6. Rating: the customer can rate the order from 1 to 5 or skip it. The used ingredients are taken out of stock.
7. Save and receipt: the order is saved as a CSV in data/orders/. A receipt with a pickup number is printed, and after 5 seconds the program starts again.
8. Admin panel: the owner can see the sales overview, burger popularity, customer ratings, stock and previous orders, and can add stock.



## 🚧 Structure

```mermaid
flowchart TD
start["Start"] --> ask_name["Ask customer name"]
ask_name --> check_admin["Username = admin?"]
check_admin -->|Yes| admin_menu["Admin menu"]
admin_menu --> password["admin password"]
check_admin -->|No| order_type["Choose order type"]
password --> invoices["check invoices"]
password --> report["Check weekly report"]
invoices --> download["Download"]
report --> check_ratings["Ratings this week?"]
check_ratings -->|Yes| show_avg["Show average rating"]
check_ratings -->|No| no_ratings["Show No ratings yet"]
show_avg --> download
no_ratings --> download

order_type --> preset_burger["Preset burger"]
order_type --> custom_burger["Custom burger"]
order_type --> extras_only["Extras only"]

preset_burger --> select_preset["Select preset burger"]
select_preset --> ask_menu["Ask if menu"]
ask_menu -->|Yes| choose_menu_items["Choose side, drink, size"]
ask_menu -->|No| skip_menu["Skip menu"]

custom_burger --> choose_bun["Choose bun"]
choose_bun --> choose_patty_type["Choose patty type"]
choose_patty_type --> choose_patty_size["Choose patty size"]
choose_patty_size --> choose_vegetables["Choose vegetables"]
choose_vegetables --> choose_sauce["Choose sauce"]
choose_sauce --> ask_menu

extras_only --> choose_menu_items

choose_menu_items --> show_summary["Show price and nutrition"]
skip_menu --> show_summary
show_summary --> continue_order["Continue order"]
show_summary --> go_payment["Go to payment"]
show_summary --> cancel_order["Cancel order"]

continue_order --> order_type
go_payment --> payment_options["Choose payment options"]

payment_options --> confirm_payment["Confirm payment"]
confirm_payment --> generate_order_number["Generate unique order number"]
generate_order_number --> save_order["Save order details to file"]
save_order --> show_goodbye["Show order number and goodbye"]
show_goodbye --> ask_rating["Ask rating 1 to 5 or Enter to skip"]
ask_rating -->|Enter| delay["wait 20 seconds"]
ask_rating -->|1 to 5| save_rating["Save rating to ratings.csv"]
ask_rating -->|Anything else| invalid_rating["Show Invalid rating"]
invalid_rating --> ask_rating
save_rating --> thanks["Show Thank you for your rating"]
thanks --> delay
delay -->|Start new order| ask_name
```
## Function tree

```text
best_burger/
├── main.py
├── menu_data.py
├── calculators.py
├── order.py
├── data/
│   ├── ingredients.csv
│   ├── preset_burgers.csv
│   ├── sides.csv
│   ├── drinks.csv
│   └── orders.csv
└── README.md
```

### UPDATED STRUCTURE

flowchart TD
    start["Start"] --> ask_name["Ask customer name"]
    ask_name --> check_admin{"Name = admin?"}

    %% ADMIN
    check_admin -->|Yes| password{"Password correct?<br/>max 3 attempts"}
    password -->|No| ask_name
    password -->|Yes| admin_menu["Admin menu"]
    admin_menu --> sales["1. Sales overview"]
    admin_menu --> popularity["2. Burger popularity"]
    admin_menu --> ratings["3. Customer satisfaction"]
    admin_menu --> stock["4. Inventory"]
    admin_menu --> prev_orders["5. Previous orders"]
    admin_menu --> add_stock["6. Add stock"]
    admin_menu -->|7. Return| ask_name

    %% CUSTOMER
    check_admin -->|No| place_order{"Place an order?"}
    place_order -->|No| goodbye["See you next time"] --> ask_name
    place_order -->|Yes| order_menu["Ordering menu<br/>+ subtotal incl. VAT"]

    order_menu -->|1| custom["Custom burger:<br/>bun, patty, cheese,<br/>vegetables, sauce"]
    order_menu -->|2| preset["Preset burger"]
    order_menu -->|3| side_only["Only side + size"]
    order_menu -->|4| drink_only["Only drink + size"]

    custom --> ask_menu{"Make a menu?"}
    preset --> ask_menu
    ask_menu -->|Yes| make_menu["Choose side, drink, size"]
    ask_menu -->|No| add_item["Add to order"]
    make_menu --> add_item
    side_only --> add_item
    drink_only --> add_item

    add_item --> show_subtotal["Show subtotal"]
    show_subtotal --> more{"Order something else?"}
    more -->|Yes| order_menu
    more -->|No| recap["Order recap:<br/>items, nutrition,<br/>allergens, subtotal"]

    recap --> confirm{"Confirm order?"}
    confirm -->|Yes| stock_check{"Enough stock?"}
    stock_check -->|No| restart
    confirm -->|No| restart{"Start again?"}
    restart -->|Yes| order_menu
    restart -->|No| cancelled["Order cancelled"] --> ask_name

    %% CHECKOUT
    stock_check -->|Yes| student{"Are you a student?"}
    student -->|Yes| student_id{"Valid Student ID?"}
    student_id -->|Yes| discount["15% discount applied"]
    student_id -->|No| no_discount["Discount declined"]
    student -->|No| total
    discount --> total["Show total incl. VAT"]
    no_discount --> total

    total --> payment["Choose payment:<br/>Cash, Card, TWINT"]
    payment --> paid["Payment confirmed"]
    paid --> rating["Rate order 1-5<br/>or skip"]
    rating --> consume["Update stock"]
    consume --> save["Save order to<br/>data/orders/order_YYYYMMDD-HHMMSS.csv"]
    save --> receipt["Print receipt<br/>with pickup number"]
    receipt --> wait["Wait 5 seconds"]
    wait --> ask_name

### UPDATED FUNCTION TREE

Best-Burgers/
├── main_bestburgers.py              # main loop: name → order → pay → save → receipt
├── pricing.py                       # VAT rates, student discount, subtotals
│   ├── subtotal()
│   ├── subtotal_prompt()
│   └── subtotal_burger()
├── order_save.py                    # checkout, saving and receipt
│   ├── student_discount()
│   ├── calculate_totals()
│   ├── total_vat_final()
│   ├── payment_confirmation()
│   ├── create_order_number()
│   ├── create_pickup_number()
│   ├── item_vat() / item_name() / item_ingredients() / item_category()
│   ├── save_order()
│   └── print_receipt()
├── filippo_workspace/               # customer ordering
│   ├── extradef.py                  # ordering_menu, ask_yes_no(), order_allergens(), order_recap()
│   ├── customburger_def.py          # load_ingredients(), menu_for(), customburger_recap(), customburger_function()
│   ├── presetburger_def.py          # load_preset(), presetburger_allergens(), presetburger_function()
│   ├── menu_def.py                  # load_sizes(), choose_size(), add_nutrition(), nutrition_text(), make_menu(), menu_function()
│   ├── sides_def.py                 # load_sides(), side_function()
│   ├── drinks_def.py                # load_drinks(), drinks_function()
│   └── onlysideanddrink_def.py      # onlyside_function(), onlydrink_function()
├── cosmin_workspace/                # admin, stock and rating
│   ├── admin.py                     # admin_login(), admin_menu()
│   ├── admin_def.py                 # sales_overview(), burger_popularity(), rating_overview(), previous_orders()
│   ├── inventory.py                 # missing(), consume(), save(), add_stock(), show_inventory_plot()
│   ├── rating.py                    # rating_system()
│   └── nutritional_calc.py          # nutritional_calculator()
├── csv lists/                       # menu data + stock
│   ├── ingredients.csv
│   ├── preset_burgers.csv
│   ├── sides.csv
│   ├── drinks.csv
│   └── sizes.csv
├── data/orders/                     # one order_YYYYMMDD-HHMMSS.csv per paid order
└── README.md
