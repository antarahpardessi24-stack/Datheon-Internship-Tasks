
import yfinance as yf
import csv
import os
from datetime import datetime


# Dictionary to store portfolio positions
portfolio = {}


# Function to fetch the latest available stock price
def get_stock_price(symbol):
    try:
        stock = yf.Ticker(symbol)

        price = stock.fast_info["last_price"]

        if price is not None and price > 0:
            return float(price)

        raise ValueError("Price unavailable")

    except Exception:
        print("Unable to fetch the latest price.")
        return None


# Function to add stocks to portfolio
def add_stock():

    symbol = input("\nEnter stock ticker (e.g. AAPL): ").upper()

    try:
        buy_price = float(input("Enter purchase price: "))
        quantity = int(input("Enter number of shares: "))

        if buy_price <= 0 or quantity <= 0:
            print("Price and quantity must be greater than zero.")
            return

        current_price = get_stock_price(symbol)

        if current_price is None:
            current_price = float(
                input("Enter current stock price manually: ")
            )

        portfolio[symbol] = {
            "buy_price": buy_price,
            "quantity": quantity,
            "current_price": current_price
        }

        print(f"\n{symbol} added successfully!")

    except ValueError:
        print("Please enter valid numeric values.")


# Function to display portfolio performance
def display_portfolio():

    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    print("\n" + "=" * 85)
    print("              STOCK PORTFOLIO PERFORMANCE REPORT")
    print("=" * 85)

    total_invested = 0
    total_value = 0

    for symbol, details in portfolio.items():

        buy_price = details["buy_price"]
        quantity = details["quantity"]
        current_price = get_stock_price(symbol)

        if current_price is None:
            current_price = details["current_price"]

        details["current_price"] = current_price

        invested = buy_price * quantity
        market_value = current_price * quantity

        gain_loss = market_value - invested

        percentage = (gain_loss / invested) * 100

        total_invested += invested
        total_value += market_value

        print(f"\nStock Symbol       : {symbol}")
        print(f"Purchase Price     : ${buy_price:.2f}")
        print(f"Current Price      : ${current_price:.2f}")
        print(f"Quantity           : {quantity}")
        print(f"Invested Amount    : ${invested:.2f}")
        print(f"Current Value      : ${market_value:.2f}")
        print(f"Gain / Loss        : ${gain_loss:.2f}")
        print(f"Gain / Loss (%)    : {percentage:.2f}%")
        print("-" * 85)

    total_gain_loss = total_value - total_invested

    if total_invested > 0:
        total_percentage = (total_gain_loss / total_invested) * 100
    else:
        total_percentage = 0

    print("\nTOTAL PORTFOLIO SUMMARY")
    print("-" * 85)
    print(f"Total Investment   : ${total_invested:.2f}")
    print(f"Current Value      : ${total_value:.2f}")
    print(f"Total Gain / Loss  : ${total_gain_loss:.2f}")
    print(f"Overall Return     : {total_percentage:.2f}%")
    print("=" * 85)


# Function to save portfolio details into CSV
def save_to_csv():

    if not portfolio:
        print("\nNo portfolio data available to save.")
        return

    filename = "portfolio_summary.csv"

    file_exists = os.path.isfile(filename)

    with open(filename, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists or os.path.getsize(filename) == 0:
            writer.writerow([
                "Date",
                "Symbol",
                "Buy Price",
                "Current Price",
                "Quantity",
                "Invested Amount",
                "Market Value",
                "Gain/Loss",
                "Gain/Loss Percentage"
            ])

        for symbol, details in portfolio.items():

            buy_price = details["buy_price"]
            current_price = details["current_price"]
            quantity = details["quantity"]

            invested = buy_price * quantity
            market_value = current_price * quantity

            gain_loss = market_value - invested
            percentage = (gain_loss / invested) * 100

            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                symbol,
                buy_price,
                current_price,
                quantity,
                round(invested, 2),
                round(market_value, 2),
                round(gain_loss, 2),
                round(percentage, 2)
            ])

    print(f"\nPortfolio saved successfully to {filename}!")


# Main menu
def main():

    while True:

        print("\n========== STOCK PORTFOLIO TRACKER ==========")
        print("1. Add Stock")
        print("2. Display Portfolio Performance")
        print("3. Save Portfolio to CSV")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ")

        if choice == "1":
            add_stock()

        elif choice == "2":
            display_portfolio()

        elif choice == "3":
            save_to_csv()

        elif choice == "4":
            print("\nThank you for using Stock Portfolio Tracker!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
