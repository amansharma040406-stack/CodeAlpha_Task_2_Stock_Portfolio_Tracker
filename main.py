"""
Stock Portfolio Tracker - CodeAlpha Task 2

A simple command-line application that calculates the total value of
a stock portfolio using manually defined (hardcoded) stock prices.
"""

import csv
from datetime import datetime

# Hardcoded stock prices (example prices in USD; these are not live market prices).
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.00,
    "MSFT": 420.00,
    "AMZN": 175.00,
    "NVDA": 880.00,
    "META": 500.00,
}


def display_available_stocks():
    """Display all stocks and their predefined prices."""
    print("\nAvailable stocks (example prices in USD):")
    print("-" * 42)
    print(f"{'Symbol':<12}{'Price (USD)':>15}")
    print("-" * 42)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<12}${price:>14,.2f}")
    print("-" * 42)


def get_positive_quantity():
    """Ask for a valid positive whole-number quantity."""
    while True:
        raw_value = input("Enter quantity: ").strip()
        try:
            quantity = int(raw_value)
            if quantity <= 0:
                print("Quantity must be greater than zero. Try again.")
                continue
            return quantity
        except ValueError:
            print("Please enter a whole number, such as 5.")


def collect_portfolio():
    """Collect stock symbols and quantities from the user."""
    portfolio = {}

    print("\nEnter the stocks you own.")
    print("Type DONE when you have finished.\n")

    while True:
        symbol = input("Stock symbol (or DONE to finish): ").strip().upper()

        if symbol == "DONE":
            break
        if not symbol:
            print("Stock symbol cannot be empty.")
            continue
        if symbol not in STOCK_PRICES:
            print(f"{symbol} is not in the available stock list. Please choose a listed symbol.")
            continue

        quantity = get_positive_quantity()
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.\n")

    return portfolio


def calculate_investment(portfolio):
    """Calculate the value of each holding and the total portfolio value."""
    rows = []
    total = 0.0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        investment = price * quantity
        total += investment
        rows.append({
            "symbol": symbol,
            "quantity": quantity,
            "price": price,
            "investment": investment,
        })

    return rows, total


def display_summary(rows, total):
    """Print a formatted portfolio summary."""
    print("\n" + "=" * 66)
    print("                 STOCK PORTFOLIO SUMMARY")
    print("=" * 66)

    if not rows:
        print("No stocks were added to your portfolio.")
        print("=" * 66)
        return

    print(f"{'Stock':<12}{'Quantity':>10}{'Price/Share':>19}{'Investment':>20}")
    print("-" * 66)

    for row in rows:
        print(
            f"{row['symbol']:<12}"
            f"{row['quantity']:>10}"
            f"${row['price']:>18,.2f}"
            f"${row['investment']:>19,.2f}"
        )

    print("-" * 66)
    print(f"{'TOTAL INVESTMENT':<41}${total:>24,.2f}")
    print("=" * 66)


def save_to_csv(rows, total):
    """Save the portfolio breakdown and total to a CSV file."""
    filename = input(
        "\nEnter CSV filename (press Enter for portfolio_summary.csv): "
    ).strip()
    if not filename:
        filename = "portfolio_summary.csv"
    if not filename.lower().endswith(".csv"):
        filename += ".csv"

    try:
        with open(filename, "w", newline="", encoding="utf-8") as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(["Stock", "Quantity", "Price per Share (USD)", "Investment (USD)"])
            for row in rows:
                writer.writerow([
                    row["symbol"],
                    row["quantity"],
                    f"{row['price']:.2f}",
                    f"{row['investment']:.2f}",
                ])
            writer.writerow([])
            writer.writerow(["", "", "Total Investment (USD)", f"{total:.2f}"])
            writer.writerow(["Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

        print(f"Portfolio successfully saved to: {filename}")
    except OSError as error:
        print(f"Could not save the file: {error}")


def main():
    """Run the Stock Portfolio Tracker."""
    print("=" * 48)
    print("          STOCK PORTFOLIO TRACKER")
    print("=" * 48)
    print("This program uses predefined example prices.")
    display_available_stocks()

    portfolio = collect_portfolio()
    rows, total = calculate_investment(portfolio)
    display_summary(rows, total)

    if rows:
        choice = input("\nWould you like to save the result as a CSV file? (y/n): ").strip().lower()
        if choice in ("y", "yes"):
            save_to_csv(rows, total)

    print("\nThank you for using Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()
