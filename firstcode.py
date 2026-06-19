print("1 - Add")
print("2 - Subtract")
print("3 - Multiply")
print("4 - Divide")
option = int(input("Select an option (1/2/3/4): "))

if(option in [1, 2, 3, 4]):
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if option == 1:
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    elif option == 2:
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    elif option == 3:
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    elif option == 4:
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Division by zero is not allowed.")
else:
    print("Invalid option selected. Please choose a valid option (1/2/3/4).")