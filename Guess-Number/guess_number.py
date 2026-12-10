# Guess the number between 1 to 100 will be the name of the game
# If the user enter any value thats not INTEGER then the program will show an "INVALID INPUT" MESSAGE 
# If the user enter a value that is "TOO HIGH" or "TO LOW" from the number we have then it will show these messages

import random

while True :
    
    chance = random.randint(1,100)

    while True:
        
        try:
            choice = int(input("Guess the number between 1 to 100 (press 0 to exit): "))

            if choice== chance:
                print("Congrats You Gussed it right")
                break
            elif choice == 0:
                break
            elif choice > chance :
                print("Too High")
            elif choice < chance:
                print ("Too Low")
            
        except ValueError:
            print("Enter Valid Input")
            continue
        
            
       
    
    if choice == 0:
        print ("Thanks For Playing")
        break

    

   