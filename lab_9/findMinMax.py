# Arlen Griswold        4-21-2026
# Lab week 7 - findMinMax

# Function 1
def listInput():
    inputList = []
    user_input = ""
    while user_input != "*":
        user_input = str(input("Enter a integer (which will be converted to a string) and enter '*' to stop: "))
        inputList.append(user_input)
        # .append adds a new item to the list
        if user_input == "*":
            inputList.remove("*")
        
    return inputList




# Function 2
def convertList(lst):
    integerList = []
    for i in range(0, len(lst)):
        try:
            integerVal = int(lst[i])
            integerList.append(integerVal)
        except ValueError:
            print(f"ERROR: The string '{lst[i]}' is not an integer...")
    return integerList




# Function 3
def findMin(lst):
    answer = lst[0]
    for i in range(0, len(lst)):
        if lst[i] < answer:
            answer = lst[i]
    return answer


# Function 4
def findMax(lst):
    answer = lst[0]
    for i in range(0, len(lst)):
        if lst[i] > answer:
            answer = lst[i]
    return answer



def main():

    stringList = listInput()
    integerList = convertList(stringList)
    minAnswer = findMin(integerList)
    maxAnswer = findMax(integerList)
    print("The min is:", minAnswer)
    print("The max is:", maxAnswer)



if __name__ == "__main__":
    main()