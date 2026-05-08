# Drills

# x = 5 + 3
# print(x)

# x = 10 -4
# print(x)

# print(6 * 2)

# print(8 // 3)
# https://www.w3schools.com/python/python_operators.asp


# print(8 % 3)


# x = 5 + 3 * 2
# print(x)


# print(10 // 4 + 1)


# print((10 // 4) + 1)
#* result = 3


# x = 7 % 4 + 2
# print(x)
#* x = 5

#! 10
# print(3 * (2 + 1))
#* result = 9

#! 11
# print(10 % 4 * 2)
#* result = 4

#! 12
# print( 10 // 4 * 2)
#* result = 4

#! 13
# x = (5 + 3) // 2
#* print(x)

#! 14
# print(9 % 5 + 6 // 2)
#* result = 7

#! 15
# print(9 // 2 + 10 % 2)


#
# DRILL SET 2: IF STATEMENTS
#

# EASY

#! 1
# if 5 > 3:
#     print("A")
#* result = A


#! 2
# if 2 > 3:
#     print("A")
#* result = the code runs but nothing is returned in terminal

#! 3
# if 4 == 4:
#     print("B")
#* result = B

# MEDIUM

#! 4
x = 5
if x > 3:
    print("A")
else:
    print("B")
#* result = A

#! 5
# x = 2
# if x > 3:
#     print("A")
# else:
#     print("B")
#* result = B

#! 6
#? Write code that prints "Even" if a number is even
# def check_even():
#     number = float(input("Enter a number to see if it is even: "))
#     if number % 2 == 0:
#         print("Number is even")
#     else:
#         print("Number is odd")


# if __name__ == "__main__":
#     check_even()

#! 7
#? Write code that prints "Positive" if a number is greater than 0

# def check_positive():
#     number = float(input("Enter a number to see if it is positive: "))
#     if number > 0:
#         print(f"Number '{number}' is positive!")
#     else:
#         print(f"Number '{number}' is negative.")

# if __name__ == "__main__":
#     check_positive()


# HARD

#! 8
# x = 5
# if x > 3 and x < 10:
#     print("YES")

#* result = YES


#! 9 

x = 0
if x == 0 or x > 10:
    print("OK")

#* result = OK


#! 10 
#? Print "A" if divisible by 2
#? Print "B" if divisible by 3
#? Print both if both are true

# def value_test():
#     number = float(input("Enter a number: "))
#     if number % 2 == 0 and number % 3 == 0:
#         print("A")
#         print("B")
#     elif number % 2 == 0:
#         print("A")
#     elif number % 3 == 0:
#         print("B")

    
# if __name__ == "__main__":
#     value_test()

#* Pattern: Single Selection, Comparison Pattern

#! 11
#? Write code that prints "Teen" if age is from 13 through 19 inclusive

# def age_check():
#     age = float(input("Enter your age: "))
#     if age > 12 and age < 20:
#         print("Teen")


# if __name__ == "__main__":
#     age_check()

#* Pattern: Single Selection, Comparison Pattern


#! 12
#? Write code that prints "Pass" if score is at least 70, otherwise print "Fail".

def score_check():
    score = float(input("Enter a score: "))
    if score >= 70:
        print("Pass")
    else:
        print("Fail")
    

if __name__ == "__main__":
    score_check()


#* Pattern: Multi-Branch Selection










