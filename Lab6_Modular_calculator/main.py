import operations

MENU = {
    "1": ("Addition", operations.add),
    "2": ("Subtraction", operations.subtract),
    "3": ("Multiplication", operations.multiply),
    "4": ("Division", operations.divide),
}


def print_menu():
    print("\n=== Modular Calculator ===")
    for key, (name, function) in MENU.items():
        print(f"{key}. {name}")
    print("5. Exit")


def get_number(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("That is not a valid number. Try again.")


def tidy(number):
    if number.is_integer():
        return int(number)
    return round(number, 2)


def run():
    while True:
        print_menu()
        option = input("Choose an option (1-5): ").strip()

        if option == "5":
            print("Goodbye!")
            break

        if option not in MENU:
            print("Invalid choice. Please select 1-5.")
            continue

        first = get_number("Enter first number: ")
        second = get_number("Enter second number: ")

        name, function = MENU[option]
        try:
            answer = function(first, second)
            print(f"{name} result: {tidy(answer)}")
        except ZeroDivisionError as problem:
            print("Error:", problem)


run()
