def calculate_total(weekly_sales: dict) -> float:
    if not isinstance(weekly_sales,dict):
        raise TypeError("weekly_sales must be a dictionary")
    
    total_revenue=0
    for revenue in weekly_sales.values():
        total_revenue+=revenue
    return total_revenue

def calculate_average(weekly_sales: dict)->float:
    if (not isinstance(weekly_sales,dict)):
       raise TypeError("weekly_sales must be a dictionary")
    
    total_revenue=calculate_total(weekly_sales)
    number_of_sales=len(weekly_sales)
    average_sales=total_revenue/number_of_sales
    return average_sales

def classify_week(week_sale,avg_sales):
    if not isinstance(week_sale,(int,float)) or not isinstance(avg_sales,(int,float)):
       raise TypeError("week_sale,avg_sales must be a number")
    if (week_sale >= avg_sales) :
       return "Above average"
    else:
        return "Below average"
    
def find_growth_weeks(weekly_sales):
    if (not isinstance(weekly_sales,dict)):
        raise TypeError("weekly_sales must be a dictionary")
    week_labels=[]
    weeks=list(weekly_sales.keys())
    for index in range(1,len(weeks)):
        current_week=weeks[index]
        prev_week=weeks[index-1]
        if weekly_sales[current_week] > weekly_sales[prev_week] :
            week_labels.append(current_week)
    return week_labels



def main():
    weekly_sales = {
        "Week 1": 12450,
        "Week 2": 14120,
        "Week 3": 9875,
        "Week 4": 15340,
        "Week 5": 18200,
        "Week 6": 16890,
        "Week 7": 11430,
        "Week 8": 21500
    }
    avg_sales=calculate_average(weekly_sales)
    total_revenue=calculate_total(weekly_sales)
    growth_weeks=find_growth_weeks(weekly_sales)
    sale_details=""
    print("LinenLane Weekly Sales Report.")
    print("----------------------------------")
    
    for week,sale in weekly_sales.items():
        classification=""
        classification=classify_week(sale,avg_sales)
        sale_details+=f"{week}:{sale},{classification}\n" 
    print(f"{sale_details}")

    print()
    print("LinenLane Weekly Sales Summary.")
    print("----------------------------------")
    print(f"Total Revenue:{total_revenue:,}")
    print(f"Average Sales:{avg_sales:,}")
    print(f"Maximum Sales:Week:{max(weekly_sales)},Sale:{max(weekly_sales.values())}")
    print(f"Minimum Sales:Week:{min(weekly_sales)},Sale:{min(weekly_sales.values())}")
    print (f"Growth Weeks:{growth_weeks}\n")

    
    with open("weekly_sales_report.txt","w") as f:
        f.write("Weekly Sales Report\n")
        f.write("-------------------------------\n")
        f.write(sale_details)
        f.write("-------------------------------\n")
        f.write(f"Total Revenue:{total_revenue:,}\n")
        f.write(f"Average Sales:{avg_sales:,}\n")
        f.write(f"Maximum Sales:{max(weekly_sales)}:{max(weekly_sales.values())}\n")
        f.write(f"Minimum Sales:{min(weekly_sales)}:{min(weekly_sales.values())}\n")
        f.write(f"Growth Weeks:{growth_weeks}\n")

if __name__=="__main__":
    main()