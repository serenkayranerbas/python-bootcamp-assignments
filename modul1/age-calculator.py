from datetime import date
from datetime import datetime

import sys
now_date = date.today()
while True: 
    day_str = input("Enter your date of birth (day) or 'q' to quit : ")
    if day_str.lower()=="q":
        print("Exit!")
        sys.exit() 
        
    elif day_str.isdigit():
        day = int(day_str)
        break
    else:
        print("Please enter a number!")

while True:
    month_str = input("Enter your birth month : ")
    if month_str.lower()=="q":
        print("Exit!")
        sys.exit() 
    elif month_str.isdigit():
        month = int(month_str)
        break
    else:
        print("Please enter a number!")

while True:
    year_str = input("Enter your birth year : ")
    if year_str.lower()=="q":
        print("Exit!")
        sys.exit() 
    elif year_str.isdigit():
        year = int(year_str)
        break
    else:
        print("Please enter a number!")

birth = date(year, month, day)
difference = (now_date - birth).days
print(20 * "*")
print(f"Your Birthday: {day}/{month}/{year}")
print(f"You lived {difference} days.")
print(20 * "*")
