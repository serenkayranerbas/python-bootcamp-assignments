import random
point=100
min_num=1
max_num=200
rand_num =random.randint(1,200)
print(f"Random Number : {rand_num}")

while True:
    number=int(input(f"Enter number ({min_num},{max_num})   :"))
    if not (min_num <= number <= max_num):
        print("Please enter a number IN RANGE!")
        continue
    if point>0:
        if rand_num < number:
            print(f"guess a number smaller than {number}")
            point-=10     
            max_num= number-1
            print(f"Point : {point}")
        elif rand_num > number:
            print(f"guess a number greater than {number}")
            point-=10 
            min_num=number+1
            print(f"Point : {point}")
        else:
            print("Congratulations!")
            point+=100
            print(f"Point : {point}")
            break
    elif point<=0 :
            print(f"Finish!{point}")
            print(rand_num)
            break