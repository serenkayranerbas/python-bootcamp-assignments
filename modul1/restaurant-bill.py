food_price=float(input("Enter Food Price : "))
tip_percentage=float(input("Enter Tip (%) : "))
people_count=int(input("Enter People Count : "))


tip=food_price *(tip_percentage/100)
total=food_price+tip
amount_per_person=total /people_count
print(20*" ")
print(f"Total amount : {total} %")
print(f"Tip : {tip} %")
print(f"Amount per persom: {amount_per_person}")