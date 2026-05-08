# imports

import random

def determineWinner(argument1, argument2):
    rock = "rock"
    paper = "paper"
    scissors = "scissors"
    draw = "draw"

    # Rock and Rock
    if argument1 == rock and argument2 == rock:
        return draw

    # Paper and Paper
    if argument1 == paper and argument2 == paper:
        return draw


    # Scissors and Scissors
    if argument1 == scissors and argument2 == scissors:
        return draw
    
    # Rock vs Scissors
    if argument1 == rock and argument2 == scissors:
        return argument1
   

    # Rock vs Paper
    if argument1 == rock and argument2 == paper:
        return argument2


    # Paper vs Rock
    if argument1 == paper and argument2 == rock:
        return argument1
    

    # Paper vs Scissors
    if argument1 == paper and argument2 == scissors:
        return argument2
  
    
    # Scissors vs Paper
    if argument1 == scissors and argument2 == paper:
        return argument1


    # Scissors vs Rock
    if argument1 == scissors and argument2 == rock:
        return argument2
    

def generateComputerMove():
    gen_move = random.choice(["rock", "paper", "scissors"])
    return gen_move


def playRound(humanMove):
    # computer_move = generateComputerMove()
    # result = determineWinner(humanMove, computer_move)

    # if result == "draw":
    #     return "Draw!"
    # elif result == humanMove:
    #     return "Human Wins!"
    # else:
    #     return "Computer Wins!"
    
    computer_move = generateComputerMove()
    print(f"Computer picked: {computer_move}")

    result = determineWinner(humanMove, computer_move)

    if result == "draw":
        return "Draw!"
    elif result == humanMove:
        return "Human Wins!"
    else:
        return "Computer Wins!"
    


def main():
    number_of_rounds = int(input("How many rounds do you want to play? Enter an odd number: "))

    while number_of_rounds % 2 == 0:
        number_of_rounds = int(input("That is even. Enter an odd number: "))

    human_wins = 0
    computer_wins = 0
    needed_wins = number_of_rounds // 2 + 1

    while human_wins < needed_wins and computer_wins < needed_wins:
        humanMove = input("Enter rock, paper, or scissors: ").lower()

        while humanMove != "rock" and humanMove != "paper" and humanMove != "scissors":
            humanMove = input("Invalid move. Enter rock, paper, or scissors: ").lower()

        result = playRound(humanMove)
        print(result)

        if result == "Human Wins!":
            human_wins = human_wins + 1
        elif result == "Computer Wins!":
            computer_wins = computer_wins + 1

        print(f"Human: {human_wins}")
        print(f"Computer: {computer_wins}")

    if human_wins > computer_wins:
        print("Human wins the game!")
    else:
        print("Computer wins the game!")




if __name__ == "__main__":
    main()

