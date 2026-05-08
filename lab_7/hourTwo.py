# Arlen Griswold        3-31-2026

# Hour 2 practice
# College database

import random

name_file = ["Bob", "Rob", "Mary", "Linda", "Noah", "Arlen", "John", "Sarah", "Arissa", "Hal", "Adarsh", "Kayla", "Dirk", "Ethan", "Miranda", "Alex", "Conner", "Jaya", "Anna", "Nicholas"]
class_file = ["Freshman", "Sophomore", "Junior", "Senior"]
major_file = ["English", "History", "Arts", "Design", "Architecture", "Chemistry", "Agriculture", "Biology", "Engineering", "Computer Science", "Business", "Pre-med"]
status_file = ["Dorm", "On-campus apartment", "Off campus", "Commuter", "Online"]

# Storage lists
names = []
classification = []
majors = []
living = []


# Creates a random "year" of students
def generateStudents():
    for i in range(0, 20):
        # names
        names_choice = name_file[i]
        names.append(names_choice)
        # classification
        classification_choice = random.choice(class_file)
        classification.append(classification_choice)
        # major
        majors_choice = random.choice(major_file)
        majors.append(majors_choice)
        # residence status
        living_choice = random.choice(status_file)
        living.append(living_choice)


# Search tool
def studentSearch():
    in_question = input("Enter the name of the student: ")
    found = False
    for i in range(0,20):
        if names[i] == in_question:
            print()
            print(" --Student Information-- ")
            print(f"Name: {names[i]} \nClassification: {classification[i]} \nMajor: {majors[i]} \nRes-Status: {living[i]}")
            print()
            found = True
    if found == False:
        print("Student was not in the database")



if __name__ == "__main__":
    generateStudents()
    studentSearch()


        