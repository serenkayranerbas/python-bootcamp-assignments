# Multiplication Quiz
import random 
point = 0
correct=0
incorrect=0

for i in range(1,11):
    first_num=random.randint(1,10)
    second_num=random.randint(1,10)
    answer=first_num*second_num
    print(f"{first_num} * {second_num} = ?")
    user_input=input("Enter answer (or 'q' to quit) = ")
    if user_input.lower() == 'q':
        print(f"Quiz finished! Your final points: {point}")
        break
    if not user_input.isdigit():
        print("Please enter a valid number.")
        continue
    if answer==int(user_input):
        point +=10
        correct+=1
        print(f"{first_num} * {second_num} = {answer}")
        print(f"------Your answer is correct !---------")
        
        # print(f"Your Point {point}")
    else:
        point-=10
        incorrect+=1
        print(f"{first_num} * {second_num} = {answer}")
        print(f"-------Your answer is incorrect. Answer:{answer}--------")
        # print(f"Your Point {point}")
print(f"-------Your Point {point}------")
print(f"Correct {correct}")
print(f"Incorrect {incorrect}")
