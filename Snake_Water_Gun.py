#Author: Sahil
# Going to build my snake water gun game
# User VS Computer 
# if user select snake > water, water>gun , gun>snake 
import time
import random
print("Welcome to the Snake Water Gun game")
options_user=["Snake","Water","Gun","Exit"]
options_computer=["Snake","Water","Gun"]

wins_against={
         "snake":"water",
         "water":"gun",
         "gun":"snake"

  }

while True:
    
    try:
        for index,option in enumerate(options_user):
            print(f"{index+1}) {option}")
        choice1=input("Please select your Role by entering number").strip()
        choice1=int(choice1)  
        if choice1>=1 and choice1<=4:
            pass
        else:
            print("Option selection out of range")
            print(" Try Again")
            continue

        selection_computer=random.choice(options_computer)
        selection_computer=selection_computer.lower()
        selection_user=options_user[choice1-1]
        selection_user=selection_user.lower()
        if not selection_user=="exit":
            print(f"So you selected {selection_user} and computer selected {selection_computer}")

        #Evaluation
        if not selection_user=="exit":
            interface="Result Processing..."
            print(interface)
            time.sleep(2)
        if selection_user=="exit":
            print("Exited")
            print("Thank You For Playing The Game")
            break
        elif selection_user==selection_computer:
            print("Result: It's a Tie")
        elif wins_against[selection_user]==selection_computer:
            print("You Win! Computer Loses")
        else:
            print("You Lose! Computer Wins")

        
    except ValueError:
        print("Error")
        print("Please enter integer for your Role selection")
        time.sleep(1)


