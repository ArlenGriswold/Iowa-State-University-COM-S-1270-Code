# Dictonary key error's


def main():
    contacts = {"Arlen": "515-357-3525", "Adarsh": "515-456-2559", "Kelly": "216-233-2363"}

    while True:
        name = input("Enter a name (or quit): ")
        if name == "quit":
            break
        try:
            print(contacts[name])
        except KeyError:
            print("Contact not found!")
    

if __name__ == "__main__":
    main()

