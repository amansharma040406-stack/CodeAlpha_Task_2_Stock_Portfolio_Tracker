# Stock Portfolio Tracker — CodeAlpha Task 2

## Project goal
A beginner-friendly Python command-line program that calculates the total investment value of a stock portfolio using manually defined stock prices.

This completes **CodeAlpha Python Programming — Task 2: Stock Portfolio Tracker**.

## Features
- Displays a list of supported stock symbols and their hardcoded example prices.
- Accepts stock symbols and share quantities from the user.
- Validates stock symbols and positive whole-number quantities.
- Allows multiple entries for the same stock and adds their quantities.
- Calculates each holding's value and the total portfolio value.
- Optionally exports the result to a CSV file.

## Project structure
```text
Stock_Portfolio_Tracker/
├── main.py
└── README.md
```

## Requirements
- Python 3.7 or newer
- No external libraries are required.

## How to run
1. Extract the ZIP file.
2. Open a terminal or command prompt in the `Stock_Portfolio_Tracker` folder.
3. Run:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

## How to use
1. Review the available stock symbols and example prices.
2. Enter a stock symbol, such as `AAPL`.
3. Enter the number of shares.
4. Repeat for other stocks.
5. Type `DONE` when you have finished.
6. Review the portfolio summary.
7. Choose `y` if you want to save a CSV report.

## Example calculation
If the user enters:
- `AAPL` — 2 shares at $180.00
- `TSLA` — 3 shares at $250.00

Then:
- AAPL investment = 2 × 180 = $360.00
- TSLA investment = 3 × 250 = $750.00
- Total investment = $1,110.00

## Important note
The stock prices are hardcoded sample values for this programming assignment. They are **not live market prices** and should not be used for real investment decisions.

## Concepts demonstrated
- Python dictionaries
- User input and output
- `while` loops and `if-else` conditions
- Functions
- Basic arithmetic
- Exception handling
- CSV file handling
