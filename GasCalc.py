# Tittle
print("=" * 48)
print(" " * 14, "PV = nRT Calculator", " " * 14)
print("=" * 48)
print("\nNOTE: Use correct units or calculations break!")
print("P: x * 10^5 Pa | V: dm^3 | n: mol | T: K")
looped = "freash"

# Getting the users choice
def get_choice():
    while True:
        choice = input("Enter ur choice: ").strip().lower()
        if choice in ["p", "v", "n", "t", "exit"]:
            print()
            print("-" * 48)
            return choice
        print("Invalid input, try again.")

# Checking for ValueErrors
def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input, try again.")

def findP():
    print("Calculating the Pressure")
    print("-" * 48)
    _, V, n, T = get_inputs("p")

    i = n * 0.08314 * T

    P = round(i / V, 3)

    print()
    print("-" * 48)
    print(f"Result: P = {P} x 10^5 Pa")
    print("-" * 48)
    return

def findV():
    print("Calculating the Volume")
    print("-" * 48)
    P, _, n, T = get_inputs("v")

    i = n * 8.314 * T
    j = P * 100

    V = round(i / j, 3)

    print()
    print("-" * 48)
    print(f"Result: V = {V} dm^3")
    print("-" * 48)
    return

def findn():
    print("Calculating the Number of Moles")
    print("-" * 48)
    P, V, _, T = get_inputs("n")

    i = P * V * 100
    j = 8.314 * T

    n = round(i / j, 3)

    print()
    print("-" * 48)
    print(f"Result: n = {n} mol")
    print("-" * 48)
    return

def findT():
    print("Calculating the Temperature")
    print("-" * 48)
    P, V, n, _ = get_inputs("t")

    i = P * V * 100
    j = 8.314 * n

    T = round(i / j, 3)

    print()
    print("-" * 48)
    print(f"Result: T = {T} K")
    print("-" * 48)
    return

def get_inputs(choice):
    P, V, n, T = None, None, None, None
    if choice != "p":
        P = get_float("Enter Pressure (x 10^5 Pa)  : ")
    if choice != "v":
        V = get_float("Enter Volume (dm^3)         : ")
    if choice != "n":
        n = get_float("Enter Moles (mol)           : ")
    if choice != "t":
        T = get_float("Enter Temperature (K)       : ")
    return P, V, n, T

while True:
    if looped == "freash":
        print("\nWhat do you want to find?")
        print("Options: P | V | n | T (or type 'exit' to quit)\n")
    else:
        print("\nWould you like to do another calculation?")
        print("Options: P | V | n | T (or type 'exit' to quit)\n")
    looped = "notfreash"
    choice = get_choice()
    match choice:
        case "p":
            findP()
        case "v":
            findV()
        case "n":
            findn()
        case "t":
            findT()
        case _:
            print("Goodbye! Good luck with your studies!")
            print("-" * 48)
            break