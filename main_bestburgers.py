# And this is how our first shared Python project begins :)
import filippo_workspace
import cosmin_workspace
import pricing
import order_save
import time
from cosmin_workspace import inventory
from cosmin_workspace.rating import rating_system

##### USER INTERFACE ELEMENTS #####
LINE = "="*50
SPACE = " "*50
SEP = "\n" + LINE + "\n"
##### USER INTERFACE ELEMENTS #####

while True:
    order = []   # every new customer starts with an empty order
    customer_name = input(f"What is your name?\n")
    print("")
    if customer_name != "admin":
        print(f"Welcome to Best burger {customer_name}!")
        print("")
        #Do you want to place an order?
        answer = filippo_workspace.extradef.ask_yes_no(f"Would you like to place an Order?\n")
        print(f"{LINE}\n") 
#if cycle to confirm if customer has confirmed or not the order, and then start again with an empty order
        if answer:
            order_confirmation = False
# when order is not confirmed it will start the order cycle
            while not order_confirmation:
                order = []
                ordering = True
                
                while ordering:
                    #show the Ordering Menu
                    for number, text in filippo_workspace.extradef.ordering_menu.items():
                        print(f"{number}. {text}")
                    # SELECTION PROMPT #      
                                  
                    print(f"{pricing.subtotal_prompt(order)}")
                    menu_choice = input(f"Enter your selection:\n").strip()  
                    print(f"{LINE}\n") 

                    while menu_choice not in filippo_workspace.extradef.ordering_menu:
                        print("Invalid choice, please enter the number of your choice.")
                        menu_choice = input(f"Enter the number:\n").strip()
                        print(f"\n{LINE}") 
#if customer choose choice 1 or 2, to make a burger it will go in this cycle
                    if menu_choice in ("1","2"):
                        if menu_choice == "1":
                            burger = filippo_workspace.customburger_def.customburger_function()
                        else:
                            burger = filippo_workspace.presetburger_def.presetburger_function()
#after they choose or built their burger they can choose if they want a menu or not and if they say yes they will enter in this cycle.
                        if filippo_workspace.extradef.ask_yes_no(f"\nWould you like to make a Menu?\n"):
                            order.append(filippo_workspace.menu_def.menu_function(burger))
                        else:
                            order.append(burger)
# if customer want only a side will go in this cycle
                    elif menu_choice == "3":
                        order.append(filippo_workspace.onlysideanddrink_def.onlyside_function())
#if customer want only drink it will go in this cycle
                    elif menu_choice == "4":
                        order.append(filippo_workspace.onlysideanddrink_def.onlydrink_function())
#at this point the program will ask to the customer if they want to order something else, and "ordering" will get a new True or False value
                    ordering = filippo_workspace.extradef.ask_yes_no(f"Would you like to order something else? (Y/N)\n")
                    print(f"\n{LINE}")
#after the customer has ordered everything they need to confirm if the order is correct
                print(f"Order for {customer_name}")
                order_confirmation = filippo_workspace.extradef.order_recap(order)
                if order_confirmation:
                    not_enough = inventory.missing(order)
                    if not_enough:
                        print(f"Sorry, we don't have enough: {', '.join(not_enough)}")
                        order_confirmation = False
# HERE IS THE STUDENT DISCOUNT       
                if order_confirmation:
                    discount_rate = 0.0
                    if filippo_workspace.extradef.ask_yes_no("Are you a student?\n"):
                        print(SEP)
                        if input("Please type your Student ID (Hint: 1234): ").strip() == pricing.STUDENT_ID:
                            discount_rate = pricing.STUDENT_DISCOUNT
                            print(SPACE)
                            print(f"The Student ID is valid: {discount_rate:.0%} discount applied.")
                            
                        else:
                            print(SPACE)
                            print("The Student ID is invalid: discount declined.")
                            
# HERE IT SHOWS THE TOTAL COST WITH OR WITHOUT DISCOUNT
                    print(SEP)                    
                    order_save.total_vat_final(order, discount_rate)

# HERE COMES THE PAYMENT CONFIRMATION
                    print(SEP)
                    payment = input(f"Choose your payment method:\n1. Cash\n2. Card\n3. Twint\n\n").strip()
                    while payment not in ("1", "2", "3"):
                        print(SEP)
                        print("Invalid choice, please enter 1, 2 or 3.")
                        print(SEP)
                        payment = input(f"Choose your payment method:\n1. Cash\n2. Card\n3. Twint\n\n").strip()
                    print(SEP)

                    print("Payment initiated\n", end="", flush=True)
                    for _ in range(3):
                        time.sleep(0.1)
                        print(".....", end="", flush=True)
                    
                    time.sleep(1)
                    print(SPACE)
                    print("\nProcessing Payment\n", end="", flush=True)
                    for _ in range(10):
                        time.sleep(0.1)
                        print(".....", end="", flush=True)
                
                    time.sleep(1)
                    print(SPACE)
                    print("\nPayment confirmed!")
                    time.sleep(1)
                    print(SEP)         
                
#if order is not confirmed they can choose between starting a new order, or quit the program
                if not order_confirmation:
                    if filippo_workspace.extradef.ask_yes_no(f"Would you like to start your order again? (Y/N)\n"):
                        print("")
                        print(f"\n No problem, let's start your order again.")
                        print(LINE)

                    else:
                        order = []
                        print(f"\nYour order has been cancelled, {customer_name}.")
                        print(f"\n{LINE}")
                        break
        else:
            print(f"See you the next time {customer_name}.\n{LINE}\n")

# HERE THE RATING SURVEY
        if order:
            rating = rating_system()
            inventory.consume(order)
            inventory.save()

# HERE THE SAVE_INVOICE BEGINS           
            order_number, pickup_number, file_path = order_save.save_order(customer_name, order, discount_rate=discount_rate, rating=rating)

# >>>> HERE COMES THE PRINTED RECEIPT 
            print(SEP)
            print("Printing the receipt with your pickup number\n", end="", flush=True)            
            for _ in range(10):
                time.sleep(0.1)
                print(".....", end="", flush=True)
            print(SPACE)              
            receipt = order_save.create_receipt(customer_name, order, order_number, pickup_number, discount_rate)
            print(SPACE)
            print(receipt)
            print(SPACE * 5)
            time.sleep(5)
            
#admin pannel
    else:
        print("Ciao Admin!")
        cosmin_workspace.admin.admin_login()