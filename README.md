# GasCalc 🧪

GasCalc is a quick and easy ideal gas calculator for students. Pick the unknown in **PV = nRT** (pressure, volume, moles or temperature), type in the other three values, and get your answer right in the terminal. It handles the unit conversions for you, so it's handy for checking homework and revising for exams. Built with Python and [Rich](https://github.com/Textualize/rich).

## Screenshot

![GasCalc home screen](images/preview_v1.png)

## Features
 
- Solve for pressure, volume, number of moles or temperature
- Clean, coloured terminal interface
- Run several calculations in one session
- Asks again if you enter an invalid option or a non-number


## Requirements

- The `rich` library

## Usage

Type `P`, `V`, `n` or `T` to choose what to solve for, or `Q` to quit.

## Units
 
| Symbol | Quantity        | Unit      |
|--------|-----------------|-----------|
| P      | Pressure        | × 10⁵ Pa  |
| V      | Volume          | dm³       |
| n      | Amount of gas   | mol       |
| T      | Temperature     | K         |

The gas constant R is taken as 8.314 J K⁻¹ mol⁻¹.

**Happy calculating!**