#Kullanıcıdan notları alıp sınıf geçip geçmediğini, harf notunu gösteren program
vize=int(input("Vize Notunuzu Giriniz :  "))
final=int(input("Final Notunuzu Giriniz :  "))

ort=vize*0.4+final*0.6
print(f"\nOrtalamanız: {ort:.2f}")

if  90 <= ort <= 100:
    print(f"Notunuz AA Ortalamanız : {ort}")
elif 85 <= ort < 90:
    print(f"Notunuz BA Ortalamanız : {ort}")
elif 80 <= ort < 85:
    print(f"Notunuz BB Ortalamanız : {ort}")
elif 75 <= ort < 80:
    print(f"Notunuz CB Ortalamanız : {ort}")
elif 70 <= ort < 75:
    print(f"Notunuz CC Ortalamanız : {ort}")
elif 65 <= ort < 70:
    print(f"Notunuz DC Ortalamanız : {ort}")
elif 60 <= ort < 65:
    print(f"Notunuz DD Ortalamanız : {ort}")
elif 50 <= ort < 60:
    print(f"Notunuz DC Ortalamanız : {ort}")
elif 0 <= ort < 50:
    print(f"Notunuz FF Kaldınız ! Ortalamanız : {ort})")
else:
    print(f"Notunuz FF Kaldınız ! Ortalamanız : {ort})")