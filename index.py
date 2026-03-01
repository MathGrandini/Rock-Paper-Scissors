
print("Welcome to Rock, Paper, Scissors Tournament!")

total_games = int(input("How many games would you like to play? "))

player_one_score = 0
player_two_score = 0

for round_number in range(1, total_games + 1):

    print("\n--- Round", round_number, "---")

    player_one = input("Player One - choose rock, paper, or scissors: ").lower() # using lower for string variable
    player_two = input("Player Two - choose rock, paper, or scissors: ").lower()

    print("Rock, Paper, Scissors... AND GO!")
    print("Player One chose:", player_one)
    print("Player Two chose:", player_two)

    if player_one == player_two:
        print("DRAW!")

    elif player_one == "rock" and player_two == "scissors":
        print("Player One wins this round!")
        player_one_score += 1

    elif player_one == "paper" and player_two == "rock":
        print("Player One wins this round!")
        player_one_score += 1

    elif player_one == "scissors" and player_two == "paper":
        print("Player One wins this round!")
        player_one_score += 1

    elif player_two == "rock" and player_one == "scissors":
        print("Player Two wins this round!")
        player_two_score += 1

    elif player_two == "paper" and player_one == "rock":
        print("Player Two wins this round!")
        player_two_score += 1

    elif player_two == "scissors" and player_one == "paper":
        print("Player Two wins this round!")
        player_two_score += 1

    else:
        print("Invalid input. Round skipped.")

    print("Current Standings:")
    print("Player One Score:", player_one_score)
    print("Player Two Score:", player_two_score)


print("\n=== Tournament Finished ===")

if player_one_score > player_two_score:
    print("Congrats Player Wins the Series!!")

elif player_two_score > player_one_score:
    print("Player Two Wins the Series.")

else:
    print("Series ended in a draw.")
    print("Tie Breaker!")

    #  using for loop
    for tiebreak in range(100):

        player_one = input("Player One - choose rock, paper, or scissors: ").lower() #lower for strings variable
        player_two = input("Player Two - choose rock, paper, or scissors: ").lower()

        print("Rock, Paper, Scissors... AND GO!")
        print("Player One chose:", player_one)
        print("Player Two chose:", player_two)

        if player_one == player_two:
            print("DRAW! Continue tie breaker...")

        elif (player_one == "rock" and player_two == "scissors") or \
             (player_one == "paper" and player_two == "rock") or \
             (player_one == "scissors" and player_two == "paper"):
            print("Congrats Player Wins the Series!!")
            break

        elif (player_two == "rock" and player_one == "scissors") or \
             (player_two == "paper" and player_one == "rock") or \
             (player_two == "scissors" and player_one == "paper"):
            print("Player Two Wins the Series.")
            break

        else:
            print("Invalid input.")