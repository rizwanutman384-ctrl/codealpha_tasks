"""CodeAlpha Task 2: A simple stock portfolio value calculator."""

# Sample prices for this programming exercise, not live market data.
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "MSFT": 420.00,
    "GOOGL": 170.00,
    "AMZN": 190.00,
}


def get_positive_quantity(prompt):
    while True:
        value = input(prompt).strip()
        try:
            quantity = int(value)
            if quantity > 0:
                return quantity
            print("Quantity must be greater than zero.")
        except ValueError:
            print("Please enter a whole number, such as 2.")


def main():
    portfolio = {}

    print("\n=== STOCK PORTFOLIO TRACKER ===")
    print("Available sample stocks:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f} per share")

    print("\nEnter the stocks you own. Type DONE when finished.")

    while True:
        symbol = input("Stock symbol: ").strip().upper()

        if symbol == "DONE":
            break
        if symbol not in STOCK_PRICES:
            print("That symbol is not in the sample price list. Try again.")
            continue

        quantity = get_positive_quantity(f"How many shares of {symbol}? ")
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity

    if not portfolio:
        print("\nNo stocks were entered.")
        return

    print("\n--- PORTFOLIO SUMMARY ---")
    total_value = 0.0

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total_value += value
        print(
            f"{symbol}: {quantity} shares x ${price:.2f} "
            f"= ${value:.2f}"
        )

    print(f"Total portfolio value: ${total_value:.2f}")

    save = input("\nSave this summary to portfolio.txt? (yes/no): ").strip().lower()
    if save in ("yes", "y"):
        with open("portfolio.txt", "w", encoding="utf-8") as file:
            file.write("Stock Portfolio Summary\n")
            for symbol, quantity in portfolio.items():
                value = STOCK_PRICES[symbol] * quantity
                file.write(f"{symbol}: {quantity} shares = ${value:.2f}\n")
            file.write(f"Total value = ${total_value:.2f}\n")
        print("Summary saved to portfolio.txt")


if __name__ == "__main__":
    main()
