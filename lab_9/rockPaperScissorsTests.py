# Lab #9

# Arlen Griswold
# Rock, Paper, Sissors



# Starting Menu

# def starting_menu():
#     valid_input = False
#     while valid_input == False:
#         input_1 = int(input("how many rounds would you like to play (enter an odd number)"))
#         if input_1 % 2 != 0:
#             valid_input = True


from rockPaperScissors import determineWinner, generateComputerMove

def test_determineWinner():

    assert determineWinner("rock", "rock") == "draw"
    assert determineWinner("paper", "paper") == "draw"
    assert determineWinner("scissors", "scissors") == "draw"
    assert determineWinner("rock", "scissors") == "rock"
    assert determineWinner("scissors", "rock") == "rock"
    assert determineWinner("rock", "paper") == "paper"
    assert determineWinner("paper", "rock") == "paper"
    assert determineWinner("paper", "scissors") == "scissors"
    assert determineWinner("scissors", "paper") == "scissors"

def test_generateComputerMove():
    possible_move = ["rock", "paper", "scissors"]
    results = []
    for i in range(1000):
        move = generateComputerMove()
        assert move in possible_move
        results.append(move)

    assert "rock" in results
    assert "paper" in results
    assert "scissors" in results











        
        

