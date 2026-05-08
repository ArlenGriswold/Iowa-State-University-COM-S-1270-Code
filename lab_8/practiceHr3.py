# Arlen Griswold            April 7th 2025
# COMS1270 Section 1
# Check essay for buzzwords flagging for AI use.

# file name for test is test_essay.txt
def read_file(filename):
    student_file = open(filename, "r")
    contents = student_file.read()
    student_file.close()
    return contents

# Buzzword checker logic
# Ref: https://gptzero.me/ai-vocabulary
def buzzword_checker(contents):
    score = 0
    contents = contents.replace(".", "")
    contents = contents.replace(",", "")
    contents = contents.replace("!", "")
    contents = contents.replace("?", "")
    # 1/2 point
    score += contents.lower().split().count("implication") * 0.5
    score += contents.lower().split().count("implications") * 0.5
    score += contents.lower().split().count("pivotal") * 0.5
    score += contents.lower().split().count("pivotals") * 0.5
    # 1 point
    score += contents.lower().split().count("insight") * 1
    score += contents.lower().split().count("insights") * 1
    score += contents.lower().split().count("stark") * 1
    score += contents.lower().split().count("starks") * 1
    score += contents.lower().split().count("milestone") * 1
    score += contents.lower().split().count("milestones") * 1
    score += contents.lower().split().count("highlight") * 1
    score += contents.lower().split().count("highlights") * 1
    # 2 point
    score += contents.lower().split().count("unwavering") * 2
    score += contents.lower().split().count("unwaverings") * 2
    score += contents.lower().split().count("underscore") * 2
    score += contents.lower().split().count("underscores") * 2
    score += contents.lower().split().count("endure") * 2
    score += contents.lower().split().count("endures") * 2
    return score
    
    # Scaler
def scaler_function(score, word_count):
    ratio = score / word_count
    #print(ratio)
    if ratio >= 0.22:
        print("Very High Chance")
    elif ratio >= 0.18 and ratio < 0.20:
        print("High Chance")
    elif ratio >= 0.16 and ratio < 0.18:
        print("Medium Chance")
    elif ratio >= 0.12 and ratio < 0.16:
        print("Low Chance")
    elif ratio >= 0.05 and ratio < 0.12:
        print("Very Low Chance")
    else:
        print("Ratio < 0.05, Automatic pass.")
    

def count_words(filename):
    file = open(filename, "r")
    contents = file.read()
    file.close()
    words = contents.split()
    return len(words)


def main():
    filename = input("Enter the files name: ")
    contents = read_file(filename)
    score = buzzword_checker(contents)
    word_count = count_words(filename)
    scaler_function(score, word_count)



if __name__ == "__main__":
    main()


