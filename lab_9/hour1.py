# Exception handling


# Try except block
# try:
#     # code that might cause an error
# except Exception:
#     # code what to do in case of error

# Finally block - prints no matter what (final catch)
# finally:
#     print(x, y, z)




# (ZeroDivisionError, TypeError, ValueError)
# 1. Try, 2. Except, 3. Finally


# try:
#     number = int(input("Enter a number"))
#     print(1 / number)
# except ZeroDivisionError:
#     print("You can't divide by zero..")
# except ValueError:
#     print("Enter only integers.")
# except Exception:
#     print("Something went wrong :(")
# finally:
#     print("you need to fix something...")


try:
    print(x)
    if not type(x) is str:
        raise TypeError("Only strings are allowed.")
except NameError:
    print("NameError - something is undefined.")
except ZeroDivisionError:
    print("Cannot divide by zero")

# Catches all error (generic)
except:
    print("There is an error")
else:
    print("No errors.")







