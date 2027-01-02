import os
import subprocess
from rich.console import Console, Group
from rich.panel import Panel
from rich.align import Align
from rich import box

console = Console(highlight=False)

def clear_screen():
    if os.name == "nt":
        subprocess.run("cls", shell=True)
    else:
        subprocess.run("clear", shell=True)

# Header panel
header_panel = Panel(
        Group (
            Align.center(
            "[bold green]GASCALC[/bold green]"
            ),
            "\n[italic]NOTE: Input values using the exact units below[/italic]",
            "[italic]P: x * 10^5 Pa | V: dm^3 | n: mol | T: K[/italic]\n",
            "[white]What would you like to solve?[/white]",
            "[white]Options: P | V | n | T (or type 'Q' to quit)[/white]",

        ),
        box=box.ROUNDED,
        border_style="bright_black",
        width=50,
)

# Another calculation panel
another_calculation_panel = Panel(
        Group (
            
            "[white]Would you like to run another calculation?[/white]",
            "[white]Options: P | V | n | T (or type 'Q' to quit)[/white]",
        ),
        box=box.ROUNDED,
        border_style="bright_black",
        width=50,
)


# Getting the users choice
def get_choice():
    print()
    while True:
        choice = console.input("[bold blue] > [/bold blue]").strip().lower()
        if choice in ["p", "v", "n", "t", "q"]:
            return choice
        console.print("[red] Invalid input, try again.[/red]")

# Checking for ValueErrors
def get_float(prompt):
    while True:
        try:
            input_float = float(console.input(prompt))
            if input_float > 0:
                return input_float
            else:
                console.print("[red] Invalid input, value must be greater than zero.[/red]")
        except:
            console.print("[red] Invalid input, try again.[/red]")

def findP():
    console.print("\n[bold yellow] Calculating the Pressure[/bold yellow]\n")

    _, V, n, T = get_inputs("p")

    i = n * 0.08314 * T

    P = round(i / V, 3)

    return f"[white] Result: P =[/white] [bold green]{P} x 10^5 Pa[/bold green]\n"

def findV():
    console.print("\n[bold yellow] Calculating the Volume[/bold yellow]\n")

    P, _, n, T = get_inputs("v")

    i = n * 8.314 * T
    j = P * 100

    V = round(i / j, 3)

    return f"[white] Result: V =[/white] [bold green]{V} dm^3[/bold green]\n"

def findn():
    console.print("\n[bold yellow] Calculating the Number of Moles[/bold yellow]\n")

    P, V, _, T = get_inputs("n")

    i = P * V * 100
    j = 8.314 * T

    n = round(i / j, 3)

    return f"[white] Result: n =[/white] [bold green]{n} mol[/bold green]\n"

def findT():
    console.print("\n[bold yellow] Calculating the Temperature[/bold yellow]\n")

    P, V, n, _ = get_inputs("t")

    i = P * V * 100
    j = 8.314 * n

    T = round(i / j, 3)

    return f"[white] Result: T =[/white] [bold green]{T} K[/bold green]\n"


def get_inputs(choice):
    P, V, n, T = None, None, None, None
    if choice != "p":
        P = get_float("[white] Enter Pressure (x 10^5 Pa)  : [/white]")
    if choice != "v":
        V = get_float("[white] Enter Volume (dm^3)         : [/white]")
    if choice != "n":
        n = get_float("[white] Enter Moles (mol)           : [/white]")
    if choice != "t":
        T = get_float("[white] Enter Temperature (K)       : [/white]")
    return P, V, n, T


def main():
    looped = "freash"
    while True:
        if looped == "freash":
            clear_screen()
            console.print(header_panel)
        else:
            console.print(result)
            console.print(another_calculation_panel)

        choice = get_choice()

        if choice != "q" and looped == "notfreash":
            clear_screen()

        looped = "notfreash"

        match choice:
            case "p":
                result = findP()
            case "v":
                result = findV()
            case "n":
                result = findn()
            case "t":
                result = findT()
            case _:
                console.print("\n[bold yellow] Goodbye! Good luck with your studies![/bold yellow]")
                break

if __name__ == "__main__":
    main()