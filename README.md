# Tip Calculator

A simple Python calculator for restaurant tips and splitting bills.

## The Problem

Splitting restaurant bills and calculating tips can be confusing when eating with friends. This program makes it easier to calculate how much each person owes.

## Features

- Calculates the tip amount.
- Calculates the total bill including the tip.
- Splits the bill equally between people.
- Compares 15%, 18%, and 20% tip amounts.

## Tech Stack

- Python 3
- Git
- GitHub

No additional libraries or databases are required.

## Setup Instructions

Install Python 3 and run the following commands:

```bash
git clone https://github.com/sharif134242/tip-calculator.git
cd tip-calculator
python3 calculator.py
```

## System Diagram

```mermaid
flowchart TD
    A[User enters bill amount] --> B[Enter tip percentage]
    B --> C[Enter number of people]
    C --> D[Python calculator]
    D --> E[Calculate tip]
    D --> F[Calculate total bill]
    D --> G[Calculate amount per person]
    D --> H[Compare tip percentages]
    E --> I[Display results]
    F --> I
    G --> I
    H --> I
```

## Example

Input:
- Bill: $100
- Tip: 20%
- People: 4

Output:
- Tip: $20.00
- Total: $120.00
- Per person: $30.00

Tip comparison:
- 15%: $15.00
- 18%: $18.00
- 20%: $20.00

## Additional Feature

The tip comparison feature allows users to compare common tip percentages before deciding how much to tip. This feature was developed on a separate branch called tip-comparison and merged into the main branch.

## Future Improvements

- Add a graphical user interface.
- Allow unequal bill splitting.
- Include sales tax calculations.
