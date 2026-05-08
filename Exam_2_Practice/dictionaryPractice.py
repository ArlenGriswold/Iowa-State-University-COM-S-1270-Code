# dictionary practice

# lst = [1, [2, 3], 4]
# lst[1][0] = 99
# lst[1][1] = 97
# lst[1].append(87)
# print(lst)


# d = {"a": 1, "b": 2}
# d["c"] = d["a"] + d["b"]
# print(d)


# d = {}
# d[1] = "one"
# d["1"] = "ONE"
# print(len(d))

# Exception types


# What exception type does Python generate for the following code?
# lst = [1, 2, 3]
# print(lst[-1])

# Index -3 -2 -1
# lst = [1, 2, 3]


# What exception type does Python generate for the following code?
# x = "5" * 2
# print(x)




# 1. 

# lst = [1, 3, 4, -8]

# def positive_sum(lst):
#     total = 0
#     for i in range(0, len(lst)):
#         if lst[i] > 0:
#             total += lst[i]
#     return total

# print(f"The sum of positive values is: {positive_sum(lst)}")



#1 

lst = [1, 2, 3, -2] # should = 3

def sum_positive(lst):
    total = 0
    for i in range(0, len(lst)):
        if lst[i] > 0:
            total += lst[i]
    return total

print(f"{sum_positive(lst)}")



#2 

lst = [1, 2, 3, 4, 5, 6]

def divisible_two(lst):
    total = 0
    for i in range(0, len(lst)):
        if lst[i] % 2 == 0:
            total += 1
    return total

print(f"{divisible_two(lst)}")

    

#6

lst = []

def two_smallest(lst):

    for i in range()


            


















# 2

# lst = [1, 2, 1, 2, 1, 2]

# def divisible_by_two(lst):
#     count = 0
#     for i in range(0, len(lst)):
#         if lst[i] % 2 == 0:
#             count += 1
#     return count

# print(f"{divisible_by_two(lst)} elements are divisble by two!")



# 3

# lst = [1, 2, 4, 5, 3, 8, 4]

# def largest_absolute(lst):
#     record = 0
#     holder = 0
#     for i in range(0, len(lst) - 1):
#         holder = lst[i+1] - lst[i]
#         if abs(holder) > record:
#             record = abs(holder)
#             holder = 0
#     return record

# print(f"The sum is: {largest_absolute(lst)}")



# 4

# lst = [2, 2, 3, 4, 5, 4, 1, 9]

# def remove_duplicates(lst):
#     lstNew = []
#     for i in range(0, len(lst) - 1):
#         if lst[i] == lst[i+1]:
#             pass
#         else:
#             lstNew.append(lst[i])
#     lstNew.append(lst[-1])
#     return lstNew

# print(f"Clean list: {remove_duplicates(lst)}")


# Function 7

# s = "banana"

# def letter_counter(s):
#     dictionary = {}
#     for i in range(0, len(s)):
#         if s[i] not in dictionary:
#             letter = s[i]
#             dictionary[letter] = 1
#         else:
#             letter = s[i]
#             dictionary[letter] += 1
#     return dictionary

# print(f"Result: {letter_counter(s)}")




# Function 8

# lst = ["caterpillar", "dog", "log"]

# def string_length(lst):
#     dictionary = {}
#     word = ""
#     length = 0
#     for i in range(0, len(lst)):
#         word = lst[i]
#         length = len(word)
#         dictionary[word] = length
#     return dictionary

# print(f"Your Dictionary fine sir: {string_length(lst)}")





# Function 9

# d = {'red': 4, 'blue': 7, 'green': 2,} 

# def sum_values(d):
#     color = 0
#     count = 0

#     for i in range(0, len(d)):
#         number = d[i]
#         count += number
#     return count

# print(f"Total is: {sum_values(d)}")






# Function 10
# def appearances(lst):
#     dictionary = {}
#     number = lst[i]
    
#     for i in range(0, len(lst)):
#         if lst[i] not in dictionary:
#             dictionary[number] = 1
#         else:
#             dictionary[number] += 1
#     return dictionary


# 11

# lst = [1, 2, 3, 2, 3, 3]


# def count_integer(lst):
#     dictionary = {}
#     #number = ""
#     #count = ""
   
#     for i in range(0, len(lst)):
#         if lst[i] not in dictionary:
#             number = lst[i]
#             dictionary[number] = 1
#         else:
#             number = lst[i]
#             dictionary[number] += 1
#     return dictionary

# print(f"Sorted dictionary: {count_integer(lst)}")






# 12

# lst =["arlen", "colette", "hal", "clem", "cortland"]

# def my_dictionary(lst):
#     dictionary = {}
#     word = ""
#     letter = ""
#     for i in range(0, len(lst)):
#         word = lst[i] 
#         letter = word[0]
#         if letter not in dictionary:
#             dictionary[letter] = [word]
#         else:
#             dictionary[letter].append(word)
#     return dictionary

# print(f"Here is your output: {my_dictionary(lst)}")




























