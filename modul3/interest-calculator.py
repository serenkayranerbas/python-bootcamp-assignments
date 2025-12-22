principal_amount=float(input("Enter principal amount : "))
year=int(input("Enter year : "))
interest_rate =float(input("Enter interest rate (%) : "))
print(f"Principal Amanout : {principal_amount} TL")
for i in range(1,year+1):
    r=principal_amount * interest_rate /100 
    principal_amount+=r
    print(f"---------{i}.year----------")
    print(f"Interest rate) : {r}")
    print(f"principal amanout : {principal_amount} TL")

