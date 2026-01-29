'''from colorama import Fore, Style, init

init(autoreset=True)

while True:
    print(Fore.CYAN + Style.BRIGHT + "\n===== SIMPLE CALCULATOR =====")
    print(Fore.YELLOW + "1. Add")
    print(Fore.YELLOW + "2. Subtract")
    print(Fore.YELLOW + "3. Multiply")
    print(Fore.YELLOW + "4. Divide")
    print(Fore.RED + "5. Exit")

    choice = input(Fore.GREEN + "Enter choice (1-5): ")

    if choice == "5":
        print(Fore.MAGENTA + "Calculator Closed 👋")
        break

    num1 = float(input(Fore.WHITE + "Enter first number: "))
    num2 = float(input(Fore.WHITE + "Enter second number: "))

    if choice == "1":
        print(Fore.GREEN + Style.BRIGHT + "Result:", num1 + num2)

    elif choice == "2":
        print(Fore.GREEN + Style.BRIGHT + "Result:", num1 - num2)

    elif choice == "3":
        print(Fore.GREEN + Style.BRIGHT + "Result:", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print(Fore.RED + "Error! Division by zero")
        else:
            print(Fore.GREEN + Style.BRIGHT + "Result:", num1 / num2)

    else:
        print(Fore.RED + "Invalid choice")
'''




# Calculator with Color & Design (No Library)

# Color codes
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
BOLD = "\033[1m"
RESET = "\033[0m"

while True:
    print(BLUE + BOLD + "\n==============================")
    print("       SIMPLE CALCULATOR      ")
    print("==============================" + RESET)

    print(YELLOW + "[1] Add (+)")
    print("[2] Subtract (-)")
    print("[3] Multiply (*)")
    print("[4] Divide (/)")
    print(RED + "[5] Exit" + RESET)
    print("-" * 30)

    choice = input(CYAN + "Enter your choice (1-5): " + RESET)

    if choice == "5":
        print(GREEN + "Calculator Closed. Goodbye!" + RESET)
        break

    num1 = float(input("Enter first number : "))
    num2 = float(input("Enter second number: "))

    print("-" * 30)

    if choice == "1":
        print(GREEN + f"Result: {num1} + {num2} = {num1 + num2}" + RESET)

    elif choice == "2":
        print(GREEN + f"Result: {num1} - {num2} = {num1 - num2}" + RESET)

    elif choice == "3":
        print(GREEN + f"Result: {num1} * {num2} = {num1 * num2}" + RESET)

    elif choice == "4":
        if num2 == 0:
            print(RED + "Error! Division by zero ❌" + RESET)
        else:
            print(GREEN + f"Result: {num1} / {num2} = {num1 / num2}" + RESET)

    else:
        print(RED + "Invalid choice!" + RESET)
