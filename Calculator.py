def get_numbers():
    while True:
        try:
            a = int(input("First Number: "))
            b = int(input("Second Number: "))
            return a, b  # Exits the loop and function if successful
        except ValueError:
            print("Invalid input! Please enter whole numbers only.\n")

while True:
    print("\nPlease choose the required operation: \n 1. Addition \n 2. Subtraction \n 3. Multiplication \n 4. Division \n 5. Exit")
    choice = input("Choice: ")

    if choice == "1":
        print("You selected Addition \nPlease provide your numbers below")
        a, b = get_numbers()
        print(f"{a} + {b} = {a + b}")
    elif choice == "2":
        print("You selected Subtraction \nPlease provide your numbers below")
        a, b = get_numbers()
        print(f"{a} - {b} = {a - b}")
    elif choice == "3":
        print("You selected Multiplication \nPlease provide your numbers below")
        a, b = get_numbers()
        print(f"{a} * {b} = {a * b}")
    elif choice == "4":
        print("You selected Division \nPlease provide your numbers below")
        a, b = get_numbers()
        try:
            print(f"{a} / {b} = {a / b}") 
        except ZeroDivisionError:
            print("Error: You cannot divide by zero.")
    elif choice == "5":
        print("Thank You")
        break
    else:
        print("Invalid Choice. Please enter a number between 1 and 5.")
