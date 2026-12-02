import csv
from pathlib import Path
import datetime as dt
import matplotlib.pyplot as plt
import operator as op
import numpy as np
import os
import pandas as pd

path =  Path("data/orders")

#definition for option 1 from admin menu: Sales Overview
def sales_overview():

    #time variables
    today = dt.datetime.now().date()
    this_week_monday = today - dt.timedelta(days = today.weekday())
    last_week_monday = this_week_monday - dt.timedelta(days=7)
    two_week_ago_monday = this_week_monday - dt.timedelta(days=14)
    three_week_ago_monday = this_week_monday - dt.timedelta(days=21)
    four_week_ago_monday = this_week_monday - dt.timedelta(days=28)

    #revenue variables
    this_week_revenue = 0
    last_week_revenue = 0
    two_week_ago_revenue = 0
    three_week_ago_revenue = 0
    four_week_ago_revenue = 0

    for order_file in path.glob("*.csv"):
    #    print(order_file.name) - test if file names are well

    #calculate each week revenue
        with open(order_file, mode="r", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            first_row = next(reader)
            order_total = float(first_row["total"])
            order_date = dt.datetime.strptime(first_row["date"], "%Y-%m-%d").date()
            if four_week_ago_monday <= order_date < three_week_ago_monday:
                four_week_ago_revenue = four_week_ago_revenue + order_total
                
            elif three_week_ago_monday <= order_date < two_week_ago_monday:
                three_week_ago_revenue = three_week_ago_revenue + order_total
            
            elif two_week_ago_monday <= order_date < last_week_monday:
                two_week_ago_revenue = two_week_ago_revenue + order_total
            
            elif last_week_monday <= order_date < this_week_monday:
                last_week_revenue = last_week_revenue + order_total
                
            elif this_week_monday <= order_date <= today:
                this_week_revenue = this_week_revenue + order_total 

    #calculate revenue diff
    this_week_diff = this_week_revenue - last_week_revenue
    last_week_diff = last_week_revenue - two_week_ago_revenue
    two_weeks_ago_diff = two_week_ago_revenue - three_week_ago_revenue
    three_weeks_ago_diff = three_week_ago_revenue - four_week_ago_revenue

    #add math error in case the previous week is empty
    if four_week_ago_revenue == 0:
        three_weeks_ago_percent = None
    else:
        three_weeks_ago_percent = three_weeks_ago_diff / four_week_ago_revenue * 100


    if three_week_ago_revenue == 0:
        two_weeks_ago_percent = None
    else:
        two_weeks_ago_percent = two_weeks_ago_diff / three_week_ago_revenue * 100


    if two_week_ago_revenue == 0:
        last_week_percent = None
    else:
        last_week_ago_percent = last_week_diff / two_week_ago_revenue * 100


    # print (last_week_revenue)
    # print (this_week_revenue)
    # print (revenue_difference_this_week_vs_last_week)
    # print (revenue_difference_last_week_vs_two_weeks_ago)
    # print (revenue_difference_two_weeks_ago_vs_three_weeks_ago)
    # print (revenue_difference_three_weeks_ago_vs_four_weeks_ago)

    # % calculator for bars
    last_week_percent = last_week_diff / two_week_ago_revenue * 100
    this_week_percent = this_week_diff / last_week_revenue * 100

    #matplotlib bars
    plt.style.use("tableau-colorblind10")

    week_labels = [
        "4 weeks ago",
        "3 weeks ago",
        "2 weeks ago",
        "Last week",
        "This week"
    ]

    week_revenues = [
        four_week_ago_revenue,
        three_week_ago_revenue,
        two_week_ago_revenue,
        last_week_revenue,
        this_week_revenue
    ]

    #solve previous week emptiness
    if three_weeks_ago_percent is None:
        three_weeks_ago_label = f"{three_weeks_ago_diff:+.2f} CHF\n(N/A)"
    else:
        three_weeks_ago_label = f"{three_weeks_ago_diff:+.2f} CHF\n({three_weeks_ago_percent:+.1f}%)"


    if two_weeks_ago_percent is None:
        two_weeks_ago_label = f"{two_weeks_ago_diff:+.2f} CHF\n(N/A)"
    else:
        two_weeks_ago_label = f"{two_weeks_ago_diff:+.2f} CHF\n({two_weeks_ago_percent:+.1f}%)"


    if last_week_percent is None:
        last_weeks_ago_label = f"{last_week_diff:+.2f} CHF\n(N/A)"
    else:
        last_weeks_ago_label = f"{last_week_diff:+.2f} CHF\n({last_week_percent:+.1f}%)"

    week_diff_change = [
        f"{four_week_ago_revenue:.2f} CHF",
        three_weeks_ago_label,
        two_weeks_ago_label,
        last_weeks_ago_label,
        f"{this_week_diff:+.2f} CHF \n ({this_week_percent:+.1f}%)"
    ]

    bars = plt.bar (week_labels, week_revenues)
    plt.title("Revenue by week")
    plt.bar_label(bars, labels = week_diff_change)
    plt.ylabel("Revenue(CHF)")
    plt.show()


#definition 2 for burger popularity
def burger_popularity():

    custom_burger_count = 0
    preset_burger_count = 0

#look for burgers
    for order_file in path.glob("*.csv"):

        with open (order_file, mode= "r", encoding= "utf-8") as csv_file:
            csv_file_reader = csv.DictReader(csv_file, delimiter=";")
            for one_row in csv_file_reader:
                burger_type = one_row["item_name"] #checks the item name
                burger_type_format = burger_type.lower() 
                if op.contains(burger_type_format, "burger"): #checks if burger exist in item_name
                    if op.contains(burger_type_format, "custom burger"):
#do the math for burgers if they exist
                        custom_burger_count = custom_burger_count + 1
                    else:
                        preset_burger_count = preset_burger_count + 1
                        

# matplotlib pie
    plt.style.use("_mpl-gallery-nogrid")

    values = [
        custom_burger_count,
        preset_burger_count
    ]

    labels = [
        "Custom Burger",
        "Preset Burger"
    ]

    def make_autopct(values):
        total = sum(values)

        def format_pie(percentage):
            count = round(percentage * total / 100)
            return f"{count} ({percentage:.1f}%)"

        return format_pie

    plt.pie(values, labels=labels, autopct=make_autopct(values))
    plt.show()


#definition for viewing previous orders
def previous_orders():    
    for one_file in path.glob("*.csv"):
        order_table = pd.read_csv(one_file, sep=";")

        print(one_file.name)
        data_show = order_table[["date", "time", "customer", "item_name", "category", "rating"]]
        print(data_show)
        order_total = order_table["total"].iloc[0]
        print(f"Order total: {order_total} CHF")
        print()