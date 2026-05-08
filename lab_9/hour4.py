# Statistics calculator



def calculate_mean(data):




def calculate_median(data):




def calculate_stdev(data):




def calculate_ci(data):







def main():


menu ={
    "1": calculate_mean,
    "2": calculate_median,
    "3": calculate_stdev,
    "4": calculate_ci,
    }

operation = input("Pick an option: ")
result = menu[choice](data)


while True:
    print(("1. Mean 2. Median 3. Std Dev 4. 95% CI 5. Quit"))
    choice = input("Pick an option: ")


if __name__ == "__main__":
    main()