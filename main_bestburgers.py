# And this is how our first shared Python project begins :)
import filippo_workspace
import cosmin_workspace
import pricing
import order_save

##### USER INTERFACE ELEMENTS #####
LINE = "="*50
SPACE = " "*50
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
        print(f"{LINE}\n{SPACE}") 
        #if cycle to confirm if customer has confirmed or not the order, and then start again with an empty order
        if answer:
            order_confirmation = False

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
                        print(f"{SPACE}\n{LINE}") 

                    if menu_choice in ("1","2"):
                        if menu_choice == "1":
                            burger = filippo_workspace.customburger_def.customburger_function()
                        else:
                            burger = filippo_workspace.presetburger_def.presetburger_function()

                        if filippo_workspace.extradef.ask_yes_no(f"\nWould you like to make a Menu?\n"):
                            order.append(filippo_workspace.menu_def.menu_function(burger))
                        else:
                            order.append(burger)
                    elif menu_choice == "3":
                        order.append(filippo_workspace.onlysideanddrink_def.onlyside_function())

                    elif menu_choice == "4":
                        order.append(filippo_workspace.onlysideanddrink_def.onlydrink_function())

                    ordering = filippo_workspace.extradef.ask_yes_no(f"Would you like to order something else? (Y/N)\n")
                    print(f"\n{LINE}")

                print(f"Order for {customer_name}")
                order_confirmation = filippo_workspace.extradef.order_recap(order)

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

            # HERE WE MUST CONTINUE THE PROGRAM > WHEN NO > THIS IS YOUR ORDER TOTAL > PAY? DISCOUNT? CANCEL?
            # AND AFTER PAYMENT > LEAVE A REVIEW FROM 1 TO 5 !!!.

        else:
            print(f"See you the next time {customer_name}.\n{LINE}\n")

# HERE THE SAVE_INVOICE BEGINS #
        if order:
            order_number, file_path = order_save.save_order(customer_name, order)
            print(LINE)
            print(SPACE)        
            print(f"Your order number is: {order_number}")    
            print(SPACE)   
            print(f"Thank you, {customer_name}, see you the next time!")    
            print(SPACE)   
            print(LINE)

    else:
        customer_name == "admin"
        print("Ciao Admin!")
        cosmin_workspace.admin.admin_login()