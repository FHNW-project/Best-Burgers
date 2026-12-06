import time
from getpass import getpass
from cosmin_workspace.admin_def import *
from cosmin_workspace.inventory import show_inventory_plot, add_stock

def admin_login():
    failed_attempts = 0
    while failed_attempts < 3:
        password = getpass("Please enter the password: ")
        if password == "password":
            print ("Welcome to the admin panel\n")
            admin_menu()
            return True
        else:
            print("password incorrect. Please try again")
            failed_attempts = failed_attempts + 1

    if failed_attempts == 3:
        print ("Maximum attempts reached")
        time.sleep(2.5)
    return False

def admin_menu():
    while "selected" != "7":
        print ("1: Sales overview") # Weekly revenue and total orders
        print ("2: Burger popularity") # Custom vs preset burgers
        print ("3: Customer satisfaction") # Average weekly rating and comparison with the previous week
        print ("4: Inventory") # Remaining quantities of ingredients
        print ("5: Previous orders") # Access to previous orders folder.
        print ("6: Add stock")
        print ("7: Return to main menu") # Exit admin panel
        selected = input("which menu you want to access? \n")
        if selected == "1":
            sales_overview()
        elif selected == "2":
            burger_popularity()
        elif selected == "3":
            rating_overview()
        elif selected == "4":
            show_inventory_plot()
        elif selected == "5":
            previous_orders()
        elif selected == "6":
            add_stock()
        elif selected == "7":
            return
        else:
            print ("invalid choice")