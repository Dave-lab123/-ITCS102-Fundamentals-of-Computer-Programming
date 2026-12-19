import getpass


# ==========================================
# TOPIC 1: PRINT STATEMENTS
# ==========================================
def run_activity_2():
    print("\n--- Activity 2: Basic Print ---")
    print("EXPLANATION: The print() function displays text (strings) or values on the screen.")
    print("Text must be wrapped inside quotation marks (\" \" or ' ').")
    print("--------------------------------")
    print("Hello, World!")
    input("\nPress Enter to continue...")


def run_activity_4():
    print("\n--- Activity 4: Escape Sequences ---")
    print("EXPLANATION: Escape sequences start with a backslash (\\) to insert special")
    print("formatting inside a string that you normally cannot type directly:")
    print(r"  \n = new line | \t = tab space | \b = backspace | \\ = slash | \" = double quote")
    print("--------------------------------")
    phrase1 = (
        "You can find happiness in \"small moments, \n\t\t"
        "and appreciate the little things\"Enjoy every moment! \b"
    )
    print(phrase1)
    input("\nPress Enter to continue...")


def menu_print():
    while True:
        print("\n=== [1] PRINT STATEMENTS ===")
        print("[1] Activity 2 - Hello, World!")
        print("[2] Activity 4 - Escape Sequences")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            run_activity_2()
        elif choice == "2":
            run_activity_4()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# TOPIC 2: VARIABLES & DATA TYPES
# ==========================================
def run_activity_3():
    print("\n--- Activity 3: Variables & Data Types ---")
    print("EXPLANATION: Variables store data in memory using a name and '='.")
    print("Core Python data types:")
    print("  str   = text (e.g., \"Dave\")")
    print("  int   = whole number (e.g., 18)")
    print("  float = decimal number (e.g., 55.3)")
    print("  bool  = True or False value")
    print("--------------------------------")
    name = "Dave Francis J. Fernandez"
    section = "BSIT-1B"
    age = 18
    allowance = 200
    weight = 55.3
    height = 172.8
    isGraduated = False

    print("My name is", name, section, "and my age is", age, "and my height is", height, "cm", "and weight", weight, "kilos")
    print("Allowance:", allowance, "| Graduated:", isGraduated)
    input("\nPress Enter to continue...")


def run_activity_6():
    print("\n--- Activity 6: Dynamic vs Static Input ---")
    print("EXPLANATION: Static values are hardcoded in the script, while dynamic")
    print("values change every run based on what the user types into input().")
    print("--------------------------------")
    name = input("Enter your name: ")
    print("Hello ", name)
    input("\nPress Enter to continue...")


def menu_variables():
    while True:
        print("\n=== [2] VARIABLES & DATA TYPES ===")
        print("[1] Activity 3 - String, Int, Float, Boolean")
        print("[2] Activity 6 - Dynamic Input Greeting")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            run_activity_3()
        elif choice == "2":
            run_activity_6()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# TOPIC 3: OPERATORS
# ==========================================
def run_activity_5():
    print("\n--- Activity 5: Arithmetic Addition ---")
    print("EXPLANATION: Arithmetic operators perform math on numbers.")
    print("Here, '+' adds two integer variables together and stores the result.")
    print("--------------------------------")
    a = 6
    b = 4
    total = a + b
    print("the sum of ", a, " and", b, " is", total)
    input("\nPress Enter to continue...")


def run_activity_7():
    print("\n--- Activity 7: Multi-Step Arithmetic ---")
    print("EXPLANATION: Demonstrates +, -, *, and // (floor division, which drops")
    print("the decimal remainder) across multiple user inputs.")
    print("Note: Only the final step's result is printed unless totals are accumulated.")
    print("--------------------------------")
    base_type = 3
    try:
        a1 = eval(input("Enter Amount --> "))
        total = a1 + base_type

        a2 = eval(input("Enter Amount --> "))
        total = a2 - base_type

        a3 = eval(input("Enter Amount ---> "))
        total = a3 * base_type

        a4 = eval(input("Enter Amount ---> "))
        total = a4 // base_type

        a5 = eval(input("Enter Amount --> "))
        total = a5 + base_type

        a6 = eval(input("Enter Amount ---> "))
        total = a6 * base_type

        a7 = eval(input("Enter Amount --> "))
        total = a7 - base_type

        a8 = eval(input("Enter Amount ---> "))
        total = a8 // base_type

        a9 = eval(input("Enter Amount --> "))
        total = a9 + base_type

        a10 = eval(input("Enter Amount ---> "))
        total = a10 // base_type

        print("Current Total Amount is --> ", total, "(Base value:", base_type, ")")
    except Exception as e:
        print("Invalid numeric input:", e)
    input("\nPress Enter to continue...")


def run_activity_8():
    print("\n--- Activity 8: String Concatenation (+=) ---")
    print("EXPLANATION: The '+=' operator appends new text onto the end of an")
    print("existing string variable without erasing what was already stored.")
    print("--------------------------------")
    favorite_foods = ""
    for rank in range(10, 1, -1):
        h = input(f"top {rank} Favorite Foods --> ")
        favorite_foods += h + ", "
    h = input("top 1 Favorite Foods --> ")
    favorite_foods += h + "."

    print("My top 10 Favorite Foods ", favorite_foods)
    input("\nPress Enter to continue...")


def run_activity_9():
    print("\n--- Activity 9: Comparison Operators ---")
    print("EXPLANATION: Comparison operators evaluate two values and return a")
    print("boolean (True or False):")
    print("  == equal | != not equal | < less than | >= greater/equal | <= less/equal")
    print("--------------------------------")
    x = 67
    y = 69
    print("x =", x, "| y =", y)
    print("x != y ->", x != y)
    print("x < y  ->", x < y)
    print("x == y ->", x == y)
    print("x >= y ->", x >= y)
    print("x <= y ->", x <= y)
    input("\nPress Enter to continue...")


def menu_operators():
    while True:
        print("\n=== [3] OPERATORS ===")
        print("[1] Activity 5 - Basic Addition")
        print("[2] Activity 7 - Multi-Step Arithmetic")
        print("[3] Activity 8 - Top 10 Foods (+=)")
        print("[4] Activity 9 - Comparison Operators")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            run_activity_5()
        elif choice == "2":
            run_activity_7()
        elif choice == "3":
            run_activity_8()
        elif choice == "4":
            run_activity_9()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# TOPIC 4: CONDITIONALS
# ==========================================
def run_activity_10():
    print("\n--- Activity 10: Login Check (if/else) ---")
    print("EXPLANATION: Uses 'if' with the logical 'and' operator to check if BOTH")
    print("the username and password match. If either fails, 'else' runs instead.")
    print("--------------------------------")
    username = "Dave"
    password = "Dave123"
    u = input("Input USERNAME ---> ")
    y = input("Input PASSWORD ---> ")

    if u == username and y == password:
        print("Welcome to the system")
    else:
        print("username or password is incorrect")
    input("\nPress Enter to continue...")


def run_activity_11():
    print("\n--- Activity 11: Masked Password Login (getpass) ---")
    print("EXPLANATION: Works like Activity 10, but uses getpass.getpass() from")
    print("Python's built-in getpass module so typed password characters stay hidden.")
    print("--------------------------------")
    username = "Dave"
    password = "Dave123"
    u = input("Input USERNAME ---> ")
    y = getpass.getpass("Input PASSWORD (hidden) ---> ")

    if u == username and y == password:
        print("Welcome to the system")
    else:
        print("username or password is incorrect")
    input("\nPress Enter to continue...")


def run_activity_13():
    print("\n--- Activity 13: Nested Conditionals (Loan Eligibility) ---")
    print("EXPLANATION: Nested if/elif/else statements place one decision inside")
    print("another, letting the program check multiple rules in sequence (age and")
    print("employment -> credit score -> income or collateral).")
    print("--------------------------------")
    try:
        age = int(input("What is your age? "))
        income = float(input("What is your yearly income? "))
        collateral = input("Do you have collateral? (yes/no) ").strip().lower()
        credit_score = int(input("What is your credit score? "))
        employed = input("Are you currently employed? (yes/no) ").strip().lower()

        if age >= 21 and employed == "yes":
            if credit_score >= 750:
                if income >= 100000:
                    print("Final rate is 4.5%")
                else:
                    print("Final rate is 5.0%")
            elif 600 <= credit_score < 750:
                if collateral == "yes":
                    print("Final rate is 7.0%")
                else:
                    print("Final rate is 8.0%")
            else:
                print("Credit score too low for a loan.")
        else:
            print("You need to be 21 years old and employed to apply for a loan.")
    except ValueError:
        print("Invalid input: age, income, and credit score must be numbers.")
    input("\nPress Enter to continue...")


def menu_conditionals():
    while True:
        print("\n=== [4] CONDITIONALS ===")
        print("[1] Activity 10 - Login Check")
        print("[2] Activity 11 - Masked Password Login (getpass)")
        print("[3] Activity 13 - Nested Loan Eligibility")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            run_activity_10()
        elif choice == "2":
            run_activity_11()
        elif choice == "3":
            run_activity_13()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# TOPIC 5: LOOPS
# ==========================================
def demo_for_loop():
    print("\n--- For Loop Multiplication Table ---")
    print("EXPLANATION: A 'for' loop repeats a fixed number of times. Here,")
    print("range(1, 11) generates numbers 1 through 10 to print each row.")
    print("--------------------------------")
    try:
        num = int(input("Enter a number: "))
        for i in range(1, 11):
            print(f"{num} x {i} = {num * i}")
    except ValueError:
        print("Please enter a valid whole number.")
    input("\nPress Enter to continue...")


def demo_while_loop():
    print("\n--- While Loop Countdown ---")
    print("EXPLANATION: A 'while' loop keeps repeating as long as its condition")
    print("remains True. Subtracting 1 each pass ensures it stops at 0.")
    print("--------------------------------")
    try:
        count = int(input("Start countdown from: "))
        while count > 0:
            print(count)
            count -= 1
        print("Done!")
    except ValueError:
        print("Please enter a valid whole number.")
    input("\nPress Enter to continue...")


def menu_loops():
    while True:
        print("\n=== [5] LOOPS ===")
        print("[1] For Loop - Multiplication Table")
        print("[2] While Loop - Countdown")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            demo_for_loop()
        elif choice == "2":
            demo_while_loop()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# TOPIC 6: LISTS
# ==========================================
def demo_list_manager():
    print("\n--- Interactive List Manager ---")
    print("EXPLANATION: A list stores multiple items in a single variable inside [ ].")
    print("You can modify it live using .append() to add items and .remove() to delete.")
    print("--------------------------------")
    items = ["Python", "Linux", "Networking"]
    while True:
        print("\nCurrent list:", items)
        print("[1] Add item   [2] Remove item   [0] Back")
        opt = input("Pick: ").strip()
        if opt == "1":
            new_item = input("Item to add: ").strip()
            if new_item:
                items.append(new_item)
        elif opt == "2":
            rem = input("Item to remove: ").strip()
            if rem in items:
                items.remove(rem)
            else:
                print("Item not found in list.")
        elif opt == "0":
            break
        else:
            print("Invalid option.")


def menu_lists():
    while True:
        print("\n=== [6] LISTS ===")
        print("[1] Interactive List Manager (append / remove)")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            demo_list_manager()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# TOPIC 7: FUNCTIONS
# ==========================================
def add_numbers(a, b):
    return a + b


def demo_functions():
    print("\n--- Functions with Parameters & Return ---")
    print("EXPLANATION: Functions ('def') bundle reusable code into a named command.")
    print("This demo passes two numbers (parameters) into add_numbers(a, b), which")
    print("calculates the sum and sends it back out using 'return'.")
    print("--------------------------------")
    try:
        x = float(input("First number: "))
        y = float(input("Second number: "))
        print("Returned sum:", add_numbers(x, y))
    except ValueError:
        print("Please enter valid numbers.")
    input("\nPress Enter to continue...")


def menu_functions():
    while True:
        print("\n=== [7] FUNCTIONS ===")
        print("[1] Parameters & Return Value Demo")
        print("[0] Back to Main Menu")
        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            demo_functions()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


# ==========================================
# STEP 6: RUN USER-DEFINED PROGRAM
# ==========================================
def run_custom_code():
    print("\n=== [8] RUN YOUR OWN PYTHON CODE ===")
    print("EXPLANATION: Uses Python's exec() inside a try/except block to safely")
    print("run the lines of code you type without crashing the main menu.")
    print("Type DONE on a new line when ready to execute.")
    print("------------------------------------")
    lines = []
    while True:
        line = input(">>> ")
        if line.strip().upper() == "DONE":
            break
        lines.append(line)

    user_code = "\n".join(lines)
    print("\n--- OUTPUT ---")
    try:
        exec(user_code)
    except Exception as e:
        print(f"Error in your code: {e}")
    input("\nPress Enter to return to Main Menu...")


# ==========================================
# HELP GUIDE
# ==========================================
def show_help():
    print("\n=== HELP / USER GUIDE ===")
    print("- Type the number next to any topic to enter its submenu.")
    print("- Type 0 inside any submenu to return to the Main Menu.")
    print("- Choose [8] to write and run your own Python code live.")
    print("- Choose [0] from the Main Menu to exit the program.")
    input("\nPress Enter to return to Main Menu...")


# ==========================================
# MAIN HUB
# ==========================================
def main_hub():
    while True:
        print("\n===========================================")
        print("  ITCS102: PYTHON FUNDAMENTALS MENU")
        print("  By: Dave Francis J. Fernandez (BSIT-1B)")
        print("===========================================")
        print("[1] Print Statements")
        print("[2] Variables & Data Types")
        print("[3] Operators")
        print("[4] Conditionals")
        print("[5] Loops")
        print("[6] Lists")
        print("[7] Functions")
        print("[8] Run User-Defined Program")
        print("[H] Help")
        print("[0] Exit")

        choice = input("\nSelect an option: ").strip().upper()

        if choice == "1":
            menu_print()
        elif choice == "2":
            menu_variables()
        elif choice == "3":
            menu_operators()
        elif choice == "4":
            menu_conditionals()
        elif choice == "5":
            menu_loops()
        elif choice == "6":
            menu_lists()
        elif choice == "7":
            menu_functions()
        elif choice == "8":
            run_custom_code()
        elif choice == "H":
            show_help()
        elif choice == "0":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1-8, H, or 0.")


main_hub()