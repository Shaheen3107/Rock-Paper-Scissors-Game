import random

game = ["Rock", "Paper", "Scissor"]

while True:
    user = input("Choose Rock/Paper/Scissor: ")
    computer = random.choice(game)

    if user == "Quit":
        print("exiting game! GoodBye")
        break

    if user not in game:
        print("Invalid entry! Please choose Rock/Paper/Scissor")
        continue

    if computer == user:
        print(f"computer chose {computer}. Tie")
    elif computer == "Rock" and user == "Scissor":
        print(f"computer chose {computer}. You lose, computer win!")
    elif computer == "Scissor" and user == "Paper":
        print(f"computer chose {computer}.You lose, computer win!")
    elif computer == "Paper" and user == "Rock":
        print(f"computer chose {computer}.You lose, computer win!")
    elif computer == "Scissor" and user == "Rock":
        print(f"computer chose {computer}.You win, computer lose!")
    elif computer == "Paper" and user == "Scissor":
        print(f"computer chose {computer}.You win, computer lose!")
    elif computer == "Rock" and user == "Paper":
        print(f"computer chose {computer}.You win, computer lose!")
    
    print()

    

    


