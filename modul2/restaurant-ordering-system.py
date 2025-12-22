
while True:
    print(25*"*")
    print("MENU")

    menu = {
        1: ("Tomato Soup" , 290),
        2: ("Classic Beef Burger" , 240),
        3: ("Cheesecake" , 480 ),
        4: ("Water" , 50),
        5: ("Margherita" , 400),
        6: ("Kebap" , 800),
        7: ("Caesar Salad" , 1200),
    }
      
    total = 0
    choice = input("Enter Product Code (or 'q' to quit)! =  ")
   
    if choice.lower()=="q":
        print(f"Quit !")
        exit()
    
    print(choice)

    if int(choice) == 1:
        total+=290
    elif int(choice) == 2:
        total+=240
    elif int(choice) == 3:
        total+=480
    elif int(choice) == 4:
        total+=50
    elif int(choice) == 5:
        total+=400
    elif int(choice) == 6:
        total+=800
    elif int(choice) == 7:
        total+=1200
    else:
        print("Invalid choice! Please select a number between 1 and 7.")
    
    
    
    
    

