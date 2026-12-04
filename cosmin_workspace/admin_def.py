import csv
from pathlib import Path
import datetime as dt
import matplotlib.pyplot as plt
import operator as op
import numpy as np
import pandas as pd

path =  Path("data/orders")

#time variables
today = dt.datetime.now().date()
this_week_monday = today - dt.timedelta(days = today.weekday())
last_week_monday = this_week_monday - dt.timedelta(days=7)
two_week_ago_monday = this_week_monday - dt.timedelta(days=14)
three_week_ago_monday = this_week_monday - dt.timedelta(days=21)
four_week_ago_monday = this_week_monday - dt.timedelta(days=28)

#definition for option 1 from admin menu: Sales Overview
def sales_overview():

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
    #avoid crash when the previous week had no sales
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
        last_week_percent = last_week_diff / two_week_ago_revenue * 100
    if last_week_revenue == 0:
        this_week_percent = None
    else:
        this_week_percent = this_week_diff / last_week_revenue * 100
    # print (last_week_revenue)
    # print (this_week_revenue)
    # print (revenue_difference_this_week_vs_last_week)
    # print (revenue_difference_last_week_vs_two_weeks_ago)
    # print (revenue_difference_two_weeks_ago_vs_three_weeks_ago)
    # print (revenue_difference_three_weeks_ago_vs_four_weeks_ago)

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

    if this_week_percent is None:
            this_week_label = f"{this_week_diff:+.2f} CHF\n(N/A)"
    else:
        this_week_label = f"{this_week_diff:+.2f} CHF\n({this_week_percent:+.1f}%)"
        week_diff_change = [
            f"{four_week_ago_revenue:.2f} CHF",
            three_weeks_ago_label,
            two_weeks_ago_label,
            last_weeks_ago_label,
            this_week_label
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
    plt.style.use("_mpl-gallery")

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


#def for viewing rating.

def rating_overview():
    #rating for median
    rating_total = 0
    rating_count = 0
    #rating avg for weeks
    four_weeks_ago_rating_total = 0
    four_weeks_ago_rating_count = 0
    three_weeks_ago_rating_total = 0
    three_weeks_ago_rating_count = 0
    two_weeks_ago_rating_total = 0
    two_weeks_ago_rating_count = 0
    last_week_rating_total = 0
    last_week_rating_count = 0
    this_week_rating_total = 0
    this_week_rating_count = 0
    
    rating_counts = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
    unrated_order_count = 0

    for order_file in path.glob("*.csv"):
        with open(order_file, mode="r", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file, delimiter=";")
            first_row = next(reader)
            rating_text = first_row["rating"].strip()
            if not rating_text:
                unrated_order_count = unrated_order_count + 1
                continue
            order_rating = int(rating_text)
            rating_counts[order_rating] = rating_counts[order_rating] + 1
            rating_count = rating_count + 1
            order_rating_date = dt.datetime.strptime(first_row["date"], "%Y-%m-%d").date()
        #four weeks
        if four_week_ago_monday <= order_rating_date < three_week_ago_monday:
            four_weeks_ago_rating_total = four_weeks_ago_rating_total + order_rating
            four_weeks_ago_rating_count = four_weeks_ago_rating_count + 1
            #three weeks
        elif three_week_ago_monday <= order_rating_date < two_week_ago_monday:
            three_weeks_ago_rating_total = three_weeks_ago_rating_total + order_rating
            three_weeks_ago_rating_count = three_weeks_ago_rating_count + 1
        #two weeks
        elif two_week_ago_monday <= order_rating_date < last_week_monday:
            two_weeks_ago_rating_total = two_weeks_ago_rating_total + order_rating
            two_weeks_ago_rating_count = two_weeks_ago_rating_count + 1
        #last week
        elif last_week_monday <= order_rating_date < this_week_monday:
            last_week_rating_total = last_week_rating_total + order_rating
            last_week_rating_count = last_week_rating_count + 1
        #this week
        elif this_week_monday <= order_rating_date <= today:
            this_week_rating_total = this_week_rating_total + order_rating
            this_week_rating_count = this_week_rating_count + 1
    
    #calculate rating average per week
    if four_weeks_ago_rating_count > 0:
        four_weeks_rating_average = four_weeks_ago_rating_total / four_weeks_ago_rating_count
    else:
        four_weeks_rating_average = None
    if three_weeks_ago_rating_count > 0:
        three_weeks_rating_average = three_weeks_ago_rating_total / three_weeks_ago_rating_count
    else:
        three_weeks_rating_average = None
    if two_weeks_ago_rating_count > 0:
        two_weeks_rating_average = two_weeks_ago_rating_total / two_weeks_ago_rating_count
    else:
        two_weeks_rating_average = None
    if last_week_rating_count > 0:
        last_week_rating_average = last_week_rating_total / last_week_rating_count
    else:
        last_week_rating_average = None
    if this_week_rating_count > 0:
        this_week_rating_average = this_week_rating_total / this_week_rating_count
    else:
        this_week_rating_average = None
    
    #charts
    print(f"Orders without a rating: {unrated_order_count}")
    if rating_count == 0:
        print("No ratings yet.")
        return

    week_labels = ["4 weeks ago", 
                "3 weeks ago", 
                "2 weeks ago", 
                "Last week", 
                "This week"
                ]
    
    week_averages = [
        four_weeks_rating_average,
        three_weeks_rating_average,
        two_weeks_rating_average,
        last_week_rating_average,
        this_week_rating_average,
    ]
    
    week_averages = [np.nan if average is None else average for average in week_averages]

    #calculate percentage of the score
    scores = list(rating_counts.keys())
    score_percentages = [
        rating_counts[score] / rating_count * 100
        for score in scores
    ]

    fig, (week_ax, rating_ax) = plt.subplots(1, 2)

    week_bars = week_ax.bar(week_labels, week_averages)
    week_ax.bar_label(week_bars, fmt="%.1f")
    week_ax.set_title("Average rating per week")

    rating_bars = rating_ax.bar(rating_counts.keys(), rating_counts.values())
    rating_ax.bar_label(rating_bars)
    rating_ax.set_title("All-time valid rating counts")
    rating_ax.set_xlabel("Rating (1–5)")
    rating_ax.set_ylabel("Orders")

    plt.show()