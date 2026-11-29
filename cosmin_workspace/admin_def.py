import csv
from pathlib import Path
import datetime as dt
import matplotlib.pyplot as plt


invoice_path = Path("data/orders")

today = dt.datetime.now().date()
this_week_monday = today - dt.timedelta(days = today.weekday())
last_week_monday = this_week_monday - dt.timedelta(days=7)
two_week_ago_monday = this_week_monday - dt.timedelta(days=14)
three_week_ago_monday = this_week_monday - dt.timedelta(days=21)
four_week_ago_monday = this_week_monday - dt.timedelta(days=28)


this_week_revenue = 0
last_week_revenue = 0
two_week_ago_revenue = 0
three_week_ago_revenue = 0
four_week_ago_revenue = 0

for order_file in invoice_path.glob("*.csv"):
#    print(order_file.name) - test if file names are well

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

revenue_difference_three_weeks_ago_vs_four_weeks_ago = four_week_ago_revenue - three_week_ago_revenue
revenue_difference_two_weeks_ago_vs_three_weeks_ago = three_week_ago_revenue - two_week_ago_revenue
revenue_difference_last_week_vs_two_weeks_ago = two_week_ago_revenue - last_week_revenue
revenue_difference_this_week_vs_last_week = last_week_revenue - this_week_revenue

print (last_week_revenue)
print (this_week_revenue)
print (revenue_difference_this_week_vs_last_week)
print (revenue_difference_last_week_vs_two_weeks_ago)
print (revenue_difference_two_weeks_ago_vs_three_weeks_ago)
print (revenue_difference_three_weeks_ago_vs_four_weeks_ago)

#matplotlib here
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

bars = plt.bar (week_labels, week_revenues)
plt.title("Revenue by week")
plt.ylabel("Revenue(CHF)")
plt.show()