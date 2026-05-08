# Arlen Griswold                3-24-2026
# Lab number 6
# Description: This script can use either function to check if
# a string contains a palindrome like tacocat


import reverseString

# Version 1
def palindromeCheckV1(user_input):
    reverse_text = reverseString.reverseStringV1(user_input)
    if user_input == reverse_text:
        return True
    else:
        return False
    

# Version 2
def palindromeCheckV2(user_input):
    length = len(user_input)
    for i in range(length // 2):
        if user_input[i] != user_input[length -1 - i]:
            return False
    return True



def main():
    user_input = input("Enter a string: ")
    result = palindromeCheckV1(user_input)
    print(result)


if __name__ == "__main__":
    main()

