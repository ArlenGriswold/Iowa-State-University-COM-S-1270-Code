# Arlen Griswold            April 7th 2025
# COMS1270 Section 1
# Reads file with emoji's and converts file by re-writing file that swaps emoji's for emoji descriptions


# Read file
def read_file(filename):
    emoji_file = open(filename, "r")
    contents = emoji_file.read()
    emoji_file.close()
    return contents

# Known dictionary
emoji_conversions = { 
        "😂": "Laughing Face",
        "🎶": "Music Notes",
        "😄": "Smiling Face",
        "👍": "Thumbs up",
}
# Function which recognizes emoji's and swaps them for descriptions
def swap_emojis_for_description(emoji_names, contents):
    swap = ""
    for char in contents:
        if char in emoji_names:
            swap += emoji_names[char]
        else:
            swap += char
    return swap


def write_file(contents, filename):
    new_name = filename.replace(".txt", "_description.txt")
    output_file = open(new_name, "w")
    output_file.write(contents)
    output_file.close()


def main():
    filename = input("Enter filename: ")
    emoji_file = read_file(filename)
    description_file = swap_emojis_for_description(emoji_conversions, emoji_file)
    write_file(description_file, filename)


if __name__ == "__main__":
    main()

