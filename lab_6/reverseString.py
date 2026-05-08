# Arlen Griswold                3-24-2026
# Lab number 6
# Description: user inputs string, one of 5 similar functions reverse
# the order of the string in various ways.


# Version 1
def reverseStringV1(user_input):
    #input_count = user_input[START:STOP:STEP]
    input_reversed = user_input[::-1]
    return input_reversed

# Version 2
def reverseStringV2(user_input):
    input_reversed = "".join(reversed(user_input))
    return input_reversed

# Version 3
def reverseStringV3(user_input):
    n = len(user_input)
    input_reversed = ""
    for i in range(n - 1, -1, -1):    #string indices start at 0
        input_reversed += user_input[i]
    return input_reversed

# Version 4
def reverseStringV4(user_input):
    input_reversed = ""
    for char in user_input:
        input_reversed = char + input_reversed
    return input_reversed


# Version 5
def reverseStringV5(user_input):
    input_reversed = ""
    i = len(user_input) - 1 #subtracts index 0
    while i > -1:
        input_reversed += user_input[i]
        i -= 1
    return input_reversed




def main():
    user_input = input("Enter a string: ")
    result_1 = reverseStringV1(user_input)
    print(result_1)

    result_2 = reverseStringV2(user_input)
    print(result_2)

    result_3 = reverseStringV3(user_input)
    print(result_3)

    result_4 = reverseStringV4(user_input)
    print(result_4)

    result_5 = reverseStringV5(user_input)
    print(result_5)


if __name__ == "__main__":
    main()

