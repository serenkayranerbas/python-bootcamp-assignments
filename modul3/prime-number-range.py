number_first=int(input("Enter first number :"))
second_first=int(input("Enter second number :"))

for i in range(number_first,second_first):
  asal = True
  if i < 2:
    continue 
  for j in range(2,i):
    if i%j==0:
      asal=False
      break
  if asal:
    print(i ,end=",")
       
      