# Lab #6
# Arlen Griswold 


# Version 2

def reverseStringV2(user_input):
    input_reversed = "".join(reversed(user_input))
    return input_reversed



def main():
    user_input = input("Enter a string: ")
    result = reverseStringV2(user_input)
    print(result)


if __name__ == "__main__":
    main()


