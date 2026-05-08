# Dictionary with exceptions for input validation
# Amazon Checkout

d = {}

def main():
    while True:
        option1 = input("Would you like to checkout? [y]es or [n]o: ").strip().lower()
        try:
            if option1 not in ("y", "n"):
                raise ValueError("Numerical values are not premitted. Enter either [y] or [n]")
            break
        except ValueError as e:
            print(f"Invalid input: {e}")

    print(f"You choose: {option1}")

main()


