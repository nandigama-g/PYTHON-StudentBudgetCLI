
# Student Budget CLI

## Project Description

A simple Python command-line application that
tracks student expenses, calculates category-wise
totals and checks spending limits.

## Requirements

- Python 3.8 or above
- No external libraries required

## Setup

1. Install Python.
2. Download or clone the project.
3. Open the project folder in VS Code.
4. Run:

python budget.py

## Run Tests

python -m unittest -v tests.py

## Features

- Accepts multiple expenses.
- Supports different expense categories.
- Rejects invalid and negative amounts.
- Calculates category-wise totals.
- Checks the spending limit.
- Displays average expense when entries exist.
- Uses Decimal for accurate monetary calculations.

## Example Sessions

### Session 1: Budget exceeded

Limit: 180
Food: 120
Travel: 80
Total: 200.00
Over budget: 20.00

### Session 2: Exact budget

Limit: 100
Food: 100
Total: 100.00
No warning.

### Session 3: Empty session

Limit: 500
No expenses entered.
Total: 0.00
Number of expenses: 0

## Rounding Policy

The project uses Decimal instead of float
for monetary calculations.

Each expense is rounded to two decimal places
using ROUND_HALF_UP.

For example, 10.456 becomes 10.46.

## Limitations

- Data is not permanently stored.
- Expenses are lost when the program exits.
- Categories are entered manually.
