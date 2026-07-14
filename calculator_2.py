history = []
first_time = True
while True:
    if first_time:
        num_1 = float(input("enter the first number: "))
        first_time = False
    else:
        num_1 = result

    operator = input("enter the operator: ")
    if operator == "sqrt" or operator == "clear" or operator == "history":
        num_2 = None
    else:
        num_2 = float(input("enter the second number: "))

    if operator == "+":
        result = num_1 + num_2
        print("your sum is: ", result)
    elif operator == "-":
        result = num_1 - num_2
        print("ur diffrence is: ", result)
    elif operator == "*": 
        result = num_1 * num_2
        print("ur multiplication is: ", result)
    elif operator == "/":
        if num_2 != 0:
            result = num_1 / num_2
            print("ur division is: ", result)
        else:
            print("error: division by zero is not allowed")
            continue
        
    elif operator == "**":
        result = num_1 ** num_2
        print("ur power is: ", result)
    elif operator == "%":
        result = num_1 % num_2
        print("ur modulus is: ", result)
    elif operator == "//":
        result = num_1 // num_2
        print("ur floor division is: ", result)
    elif operator == "sqrt":
        if num_1 >= 0:
            result = num_1 ** 0.5
            print("ur square root is: ", result)
            history.append(f"sqrt({num_1}) = {result}")
        else:
            print("error: square root of negative number is not allowed")
            history.append(f"sqrt({num_1}) = error: square root of negative number is not allowed")
            continue
    elif operator == "clear":
        first_time = True
        print("calculator cleared")
        continue
    elif operator == "history":
        if history:
            print("Calculation History:")
            for entry in history:
                print(entry)
        else:
            print("No calculations yet.")
        continue
    elif operator == "history clear":
        history.clear()
        print("Calculation history cleared.")
        continue
    else:
        print("not a valid operator")
        continue
    if operator != "sqrt":
        history.append(f"{num_1} {operator} {num_2} = {result}")
    continue_calc = input("wanna continue calculation (y/n): ")
    if continue_calc.lower() == "n":
        print("thank you for using the calculator")
        break 