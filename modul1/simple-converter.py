#Basit Dönüştürücü: Metre- Feet, Kilogram-Pound dönüştürücüsü
"""
1meters=3,28feet
1kg=2.204 pounds
"""
while True:
    print("------ Please select a transaction ------")
    print("1. Meter to Feet")
    print("2. Feet to Meter")
    print("3. Kilogram to Pound")
    print("4. Pound to Kilogram")
    choose = input("Lütfen işlemi seçiniz : ")
    if choose.lower() == 'q':
        print(f"Quit")
        break
    try:
        choose = int(choose)
    except ValueError:
        print("Geçersiz seçim! Tekrar deneyin.")
        continue
    if choose==1:
        print("---Meters-feet dönüşümü---")
        meters=int(input("Enter Meters :"))
        feet=meters*3.28084
        print(f"{feet} feet")
    elif choose==2:
        print("---Feet to Meter---")
        feet=float(input("Enter Feet:"))
        meter = feet / 3.28084
        print(f"{meter} meters")
    elif choose==3:
        print("---Kilogram to Pound---")
        kg=float(input("Enter kilogram:"))
        pound = kg * 2.205
        print(f"{pound} pound")
    elif choose==4:
        print("---Kilogram to Pound to---")
        kg=float(input("Enter kilogram:"))
        pound = kg * 2.205
        print(f"{pound} pound")
    elif choose==4:
        print("---Pound to Kilogram---")
        pound=float(input("Enter pound:"))
        kg = pound * 2.205
        print(f"{kg} kg")
    else:
        print("Lütfen geçerli bir değer giriniz!")
        break


