# Loop
# ask: roll the dice(there are two dice) ?
# If the user enter yes then we have to generate two random numbers 
# And the numbers has to be printed
# If the user enters no then we are gonna exit our program  
# Print : thank You message 
# Terminate 
# If the user enter something thats not yes or no then we will print message saying : INVALID INPUT 

import random

while True:
    choice = input("Roll the dice (Yes/No): ").lower()

    if choice == "yes":
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)
        print(f"({dice1}, {dice2})")

    elif choice == "no":
        break

    else:
        print("Please Enter Valid Input")

print("Thank You For Playing")