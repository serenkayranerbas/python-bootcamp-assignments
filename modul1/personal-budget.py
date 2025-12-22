"""
Kişisel Bütçe:
Gelir ve giderleri alıp kalan parayı hesaplayan program.
"""
'''
1. Get total income from the user.
2. Get total expenses from the user.
3. Calculate the remaining amount: remaining = income - expenses.
4. If remaining is positive → print profit.
5. If remaining is negative → print loss.
6. If remaining is zero → print break-even.
'''

while True:
    
    income = float(input("Enter your total income: "))
    expenses=float(input("Enter your total expenses: "))
    remaining= income - expenses

    if(remaining>0):
        print(f"------You made a profit of {remaining} units.-----")
    elif(remaining<0):
        print(f"------Shortfall of {remaining} units.-----")
        break