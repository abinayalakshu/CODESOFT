import random

choices = ["rock", "paper", "scissors"]

user_score = 0
comp_score = 0

while True:
    user = input("\nEnter rock/paper/scissors: ").lower()

    if user not in choices:
        print("Invalid choice")
        continue

    comp = random.choice(choices)

    print("You:", user)
    print("Computer:", comp)

    if user == comp:
        print("It's a tie")

    elif (user == "rock" and comp == "scissors") or \
         (user == "paper" and comp == "rock") or \
         (user == "scissors" and comp == "paper"):
        print("You win")
        user_score += 1

    else:
        print("You lose")
        comp_score += 1

    print("Score -> You:", user_score, " Computer:", comp_score)

    again = input("Play again? (yes/no): ")
    if again != "yes":
        break
