income=int(input("Gelirinizi Giriniz : "))

if 0 < income <= 10000:
     tax_rate=0.10

elif  10000 < income < 30000:
     tax_rate= 0.15

elif  30000<income<70000:
     tax_rate= 0.20

elif  70000<income:
     tax_rate= 0.30

else:
     print("Hatalı giriş! Gelir 0'dan küçük olamaz.")

tax=income*tax_rate
net_income=income-tax
print(f"Income : {income:.2f}")
print(f"Tax : {tax:.2f}")
print(f"Tax Rate: %{tax_rate*100:.2f}")
print(f"Net Income : {net_income:.2f}")
