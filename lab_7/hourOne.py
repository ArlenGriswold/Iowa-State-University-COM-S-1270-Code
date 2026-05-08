# Arlen Griswold        3-31-2026

# Hour 1 practice
# Password generator

import random

lst = []
def passwordGenerator():
    user_input = input( "Enter 10 random variables (letters, and numbers only)")

    # Check for length of 10
    if len(user_input) == 10:
        # put user input into list
        for i in range(0, 10):
            stringVal = user_input[i] 
            lst.append(stringVal)
    else:
        user_input = print("You did not enter 10 variables, try again: ")

    

def generator():
    for i in range(0,5):
        password = ""
        for j in range(0, 8): # 8 Characters per password
            password = password + lst[random.randint(0, len(lst) - 1)]
        print(f"Password {i + 1} is:{password}" )




if __name__ == "__main__":
    passwordGenerator()
    generator()



