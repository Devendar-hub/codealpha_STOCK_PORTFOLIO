# Hardcoded stock prices
stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 140,
    "MICROSOFT": 330,
    "AMAZON": 125
}

portfolio = {}   # stores stock name -> quantity
total_investment = 0

print("=== Stock Portfolio Tracker ===")
print("Available stocks:", ", ".join(stock_prices.keys()))
print("Type 'done' when you have finished adding stocks.\n")

# Collect user input
while True:
    stock = input("Enter stock name: ").upper().strip()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found. Please choose from the available list.\n")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))
        if quantity <= 0:
            print("Quantity must be greater than 0.\n")
            continue
    except ValueError:
        print("Please enter a valid whole number.\n")
        continue

    # Add to portfolio (combine if the stock was entered before)
    portfolio[stock] = portfolio.get(stock, 0) + quantity
    print(f"Added {quantity} share(s) of {stock}.\n")

# Calculate and display results
print("\n=== Portfolio Summary ===")
summary_lines = []

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    total_investment += value
    line = f"{stock}: {quantity} x ${stock_prices[stock]} = ${value}"
    print(line)
    summary_lines.append(line)

print(f"\nTotal Investment Value: ${total_investment}")

# Optional: save to a text file
if portfolio:
    save = input("\nSave result to a file? (yes/no): ").lower().strip()
    if save == "yes":
        with open("portfolio.txt", "w") as file:
            file.write("=== Portfolio Summary ===\n")
            for line in summary_lines:
                file.write(line + "\n")
            file.write(f"\nTotal Investment Value: ${total_investment}\n")
        print("Saved to portfolio.txt")
else:
    print("No stocks were added.")