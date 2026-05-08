# Arlen Griswold            3-24-2026
# Lab number 6
# Description: This program finds the starting index of a substring
# inside a string using three different methods.

# Version 1
def findSubStringV1(user_input, sub_string):
    return user_input.find(sub_string)


# Version 2
def findSubStringV2(user_input, sub_string):
    if sub_string in user_input:
        return user_input.index(sub_string)
    else:
        return -1


# Version 3
def findSubStringV3(user_input, sub_string):
    for i in range(len(user_input) - len(sub_string) + 1):
        match = True

        for j in range(len(sub_string)):
            if user_input[i + j] != sub_string[j]:
                match = False
                break

        if match:
            return i

    return -1


# Main
def main():
    print("Choose a version:")
    print("1 - use .find()")
    print("2 - use .index()")
    print("3 - compare characters manually")

    choice = input("Enter 1, 2, or 3: ")
    user_input = input("Enter a string: ")
    sub_string = input("Enter substring: ")

    if choice == "1":
        result = findSubStringV1(user_input, sub_string)
    elif choice == "2":
        result = findSubStringV2(user_input, sub_string)
    elif choice == "3":
        result = findSubStringV3(user_input, sub_string)
    else:
        print("Invalid choice")
        return

    print(result)


if __name__ == "__main__":
    main()

