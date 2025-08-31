import calc_art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

math_dict = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

math_dict["*"](4, 8)


def calculator():
    print(calc_art.logo)

    first_number = float(input("What is your first number? "))

    for symbol in math_dict:
        print(symbol)

    operation = input("Pick an operation: ")
    second_number = float(input("What's the next number? "))

    result = math_dict[operation](first_number, second_number)
    print(f"{first_number:.2f} {operation} {second_number:.2f} = {result:.2f}")

    calculator_continue = True
    while calculator_continue:
        stored_number = result
        user_continue = input(f"Type 'y' to continue calculating with {result:.2f}, or type 'n' to start a new calculation: ").lower()
        if user_continue == "y":
            for symbol in math_dict:
                print(symbol)
            operation = input("Pick an operation: ")
            second_number = float(input("What's the next number? "))
            result = math_dict[operation](stored_number, second_number)
            print(f"{stored_number:.2f} {operation} {second_number:.2f} = {result:.2f}")
        elif user_continue == "n":
            calculator_continue = False
            print("\n" * 40)
            calculator()
            break

calculator()