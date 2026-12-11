# Ask the user to make a choice 
# If the choice is not valid Print an error 
# Let the computer to make a choice 
# print choices (emojis)
# Determine the winner 
# Ask the user if they wanna continue
# If not 
#      : Terminate

import random 
game_active = True
winning_combination={
    ("Rock","Scissor"),
    ("Paper","Rock"),
    ("Scissors","Rock")
}
cho = ["Rock", "Paper", "Scissors"]

while game_active:
    choices= input("Rock, Paper, Scissors?:   ").title().strip()
    pick = random.choice(cho)

    if choices not in cho:
        print("Please Enter Valid Input ")
        continue
    if choices == pick:
        print(f"You Pick {choices}")
        print(f"Comnputer Pick {pick}")
        print("its a tie")
        continue
    
    if (choices,pick) in winning_combination:
        print(f"You Pick {choices}")
        print(f"Comnputer Pick {pick}")
        print("You Won")
    else:
        print(f"You Pick {choices}")
        print(f"Comnputer Pick {pick}")
        print("You Loose")
    
    option= input("Do you wanna continue? (yes/no): ").lower()
    if option=="yes":
        continue
    elif option=="no":
        game_active = False
    else:
        print("Please Enter a valid input")
        game_active = False

print("Thanks for playing")
        


    