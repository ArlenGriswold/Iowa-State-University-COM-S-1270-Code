# Arlen Griswold            April 6th 2025
# COMS1270 Section 1
# Description




def analyzeBook(title):
    count = {}
    with open(title, 'r') as f:
        for line in f:
            for word in line.split():
                word = word.replace('_', '').replace('"', '').replace(',', '').replace('.', '')
                word = word.replace('-', '').replace('?', '').replace('!', '').replace("'", "")
                word = word.replace('(', '').replace(')', '').replace(':', '').replace('[', '')
                word = word.replace(']', '').replace(';', '')
                word = word.lower()
                if word.isalpha():
                    if word in count:
                        count[word] = count[word] + 1
                    else:
                        count[word] = 1
    return count
             

def outputAnalysis(counts, title):
    new_name = title.replace(".txt", "_analysis.txt")
    keys = list(counts.keys())
    keys.sort()
    with open(new_name, 'w') as out:
        for word in keys:
            out.write(word + " " + str(counts[word]) + '\n')


def main():
    title = input("Enter filename: ")
    countDict = analyzeBook(title)
    outputAnalysis(countDict, title)



if __name__ == "__main__":
    main()




