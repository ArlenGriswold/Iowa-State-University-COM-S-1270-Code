# Arlen Griswold            April 6th 2025
# COMS1270 Section 1
# Sorting a list alphabetically

file = open("not_alphabetical.txt", "r")
contents = file.read()
file.close()

items = contents.split("\n")
items.sort()
# Output back out on .txt file
output = "\n".join(items)
out_file = open("alphabetical.txt", "w")
out_file.write(output)
out_file.close()


