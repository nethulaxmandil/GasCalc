# PV = nRT Calculator

A simple Python-based calculator that uses the **Ideal Gas Law (PV = nRT)** to calculate any one of the four variables: Pressure (P), Volume (V), Number of Moles (n), or Temperature (T).

## Features

- Calculate **Pressure (P)**
- Calculate **Volume (V)**
- Calculate **Number of Moles (n)**
- Calculate **Temperature (T)**
- Interactive command-line interface.
- Input validation to handle invalid numerical inputs.
- Option to perform multiple calculations without restarting the program.
- Option to exit whenever you want.

## Requirements

- No external libraries required.

## Units

**Make sure to use the correct units when entering values.**

| Variable | Unit |
|---|---|
| Pressure (P) | × 10⁵ Pa |
| Volume (V) | dm³ |
| Number of Moles (n) | mol |
| Temperature (T) | K |

The calculator uses the ideal gas constant:

\[
R = 8.314\ \text{J mol}^{-1}\text{K}^{-1}
\]

## How to Use

1. Run the program.
2. Choose the variable you want to calculate (`P`, `V`, `n`, or `T`).
3. Enter the values of the remaining three variables when prompted.
4. The program calculates and displays the result, rounded to three decimal places.
5. Choose another calculation or type `exit` to quit.

## Example

```text
What do you want to find?
Options: P | V | n | T (or type 'exit' to quit)

Enter ur choice: p

------------------------------------------------
Calculating the Pressure
------------------------------------------------
Enter Volume (dm^3)         : 24
Enter Moles (mol)           : 1
Enter Temperature (K)       : 300

------------------------------------------------
Result: P = 1.039 x 10^5 Pa
------------------------------------------------
```

## The Formula

The Ideal Gas Law:

\[
PV = nRT
\]

Rearranged formulas used by the calculator:

- **Pressure:** \(P = \frac{nRT}{V}\)
- **Volume:** \(V = \frac{nRT}{P}\)
- **Moles:** \(n = \frac{PV}{RT}\)
- **Temperature:** \(T = \frac{PV}{nR}\)


**Happy calculating!** 🧪