# Arlen Griswold            April 7th 2025
# COMS1270 Section 1
# Digital Signature Software


# file name: job_offer.txt


def read_file(filename):
    student_file = open(filename, "r")
    contents = student_file.read()
    student_file.close()
    return contents


def sign_document(contents, date, hr_name, hr_init, mgr_name, mgr_init, coo_name, coo_init):
    contents = contents.replace("[DATE]", date)
    contents = contents.replace("[HR_SIG]", hr_name)
    contents = contents.replace("[HR_INIT]", hr_init)
    contents = contents.replace("[MANAGER_SIG]", mgr_name)
    contents = contents.replace("[MANAGER_INIT]", mgr_init)
    contents = contents.replace("[COO_SIG]", coo_name)
    contents = contents.replace("[COO_INIT]", coo_init)
    return contents


def write_file(signed_text, filename):
    new_name = filename.replace(".txt", "_signed.txt")
    output_file = open(new_name, "w")
    output_file.write(signed_text)
    output_file.close()


def get_initials(name):
    words = name.split()
    initials = ""
    for word in words:
        initials += word[0].upper()
    return initials


def main():
    filename = input("Enter document filename: ")
    date = input("Enter date: ")
    HR_name = input("Enter name of the HR worker: ")
    #HR_int = input("Human Resource signee int: ")
    MGR_name = input("Enter name of manager: ")
    #MGR_int = input("Manager signee initials int:  ")
    COO_name = input("Enter name of chief Operating Officer: ")
    #COO_int = input("chief Operating Officer int: ")

    contents = read_file(filename)
    signed = sign_document(contents, date, HR_name, get_initials(HR_name), MGR_name, get_initials(MGR_name), COO_name, get_initials(COO_name))
    write_file(signed, filename)


if __name__ == "__main__":
    main()

