# Arlen Griswold            3-24-2026
# Lab number 6
# Description:


# Version 1
def findsubStringV1(user_input, sub_string):
    output = user_input.find(sub_string)
    return output
    

# Version 2


# Version 3


# Main 
def main(user_input):
    user_input = input("Enter a string: ")
    sub_string = input("Enter substring: ")
    result = findsubStringV1(user_input, sub_string)
    print(result)



if __name__ == "__main__":
    main()
