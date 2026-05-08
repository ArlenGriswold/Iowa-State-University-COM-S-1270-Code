# Arlen Griswold            April 5th 2025
# COMS1270 Section 1
# Description

def main():
    filename = input("Enter filename: ")
    raw_text = read_file(filename)
    clean_text = removeNonASCII(raw_text)
    write_file(clean_text, filename)


def read_file(filename):
    file = open(filename, "r")
    contents = file.read()
    file.close()
    return contents


def removeNonASCII(text):
    clean = ""
    for char in text:
        # function returns the number representing the unicode code of a specified character
        if ord(char) <= 127: 
            clean += char
    return clean


def write_file(clean_text, filename):
    new_name = filename.replace(".txt", "_clean.txt")
    output_file = open(new_name, "w")
    output_file.write(clean_text)
    output_file.close()


if __name__ == "__main__":
    main()

