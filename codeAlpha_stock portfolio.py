# ==========================================
#       STOCK PORTFOLIO TRACKER
#        CodeAlpha Internship Task 2
# ==========================================

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 135,
    "NFLX": 450,
    "META": 300
}

portfolio = {}

print("=" * 50)
print("        STOCK PORTFOLIO TRACKER")
print("=" * 50)

while True:
    stock = input("\nEnter Stock Symbol (Example: AAPL): ").upper()

    if stock not in stock_prices:
        print("❌ Stock not available in our portfolio.")
        print("Available Stocks:", ", ".join(stock_prices.keys()))
        continue

    try:
        quantity = int(input(f"Enter Quantity of {stock}: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            continue

        if stock in portfolio:
            portfolio[stock] += quantity
        else:
            portfolio[stock] = quantity

    except ValueError:
        print("Please enter a valid integer.")
        continue

    choice = input("\nDo you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

# Display Portfolio
print("\n" + "=" * 60)
print("{:<10} {:<10} {:<12} {:<12}".format(
    "Stock", "Quantity", "Price", "Total"))
print("=" * 60)

grand_total = 0

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    total = price * quantity
    grand_total += total

    print("{:<10} {:<10} ${:<11} ${:<10}".format(
        stock, quantity, price, total))

print("=" * 60)
print(f"Total Investment Value = ${grand_total}")
print("=" * 60)

# Save to File
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":
    filename = "portfolio_report.txt"

    with open(filename, "w") as file:
        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("=" * 50 + "\n")

        file.write("{:<10} {:<10} {:<12} {:<12}\n".format(
            "Stock", "Quantity", "Price", "Total"))

        file.write("=" * 50 + "\n")

        for stock, quantity in portfolio.items():
            price = stock_prices[stock]
            total = price * quantity

            file.write("{:<10} {:<10} ${:<11} ${:<10}\n".format(
                stock, quantity, price, total))

        file.write("=" * 50 + "\n")
        file.write(f"Total Investment Value = ${grand_total}\n")

    print(f"\n✅ Report saved successfully as '{filename}'")

else:
    print("\nReport not saved.")

print("\nThank you for using Stock Portfolio Tracker!")