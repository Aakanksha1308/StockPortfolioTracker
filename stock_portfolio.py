
# CodeAlpha Python Internship - Task 2
# Project: Stock Portfolio Tracker

# Step 1: Store stock symbols and their prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

# Store the user's portfolio
portfolio = {}

print("====================================")
print("       STOCK PORTFOLIO TRACKER")
print("====================================")

print("\nAvailable Stocks and Prices:")

# Display available stocks
for symbol, price in stock_prices.items():
    print(f"{symbol} : ${price}")

print("\nEnter stock details below.")
print("Type DONE when you finish entering stocks.")

# Step 2: Accept multiple stocks from the user
while True:

    stock_symbol = input("\nEnter stock symbol: ").strip().upper()

    # Step 3: Check whether the user wants to finish
    if stock_symbol == "DONE":
        break

    # Step 4: Validate the stock symbol
    if stock_symbol not in stock_prices:
        print("Error: Stock symbol not available. Please try again.")
        continue

    # Step 5: Accept stock quantity
    quantity_input = input("Enter quantity: ").strip()

    # Step 6: Validate quantity
    if not quantity_input.isdigit():
        print("Error: Please enter a positive whole number.")
        continue

    quantity = int(quantity_input)

    if quantity <= 0:
        print("Error: Quantity must be greater than zero.")
        continue

    # Step 7: Add stock quantity to portfolio
    if stock_symbol in portfolio:
        portfolio[stock_symbol] += quantity
    else:
        portfolio[stock_symbol] = quantity

    print(f"{quantity} shares of {stock_symbol} added successfully.")

# Step 8: Calculate and display portfolio summary
if len(portfolio) == 0:

    print("\nNo stocks were added to your portfolio.")

else:

    print("\n====================================")
    print("         PORTFOLIO SUMMARY")
    print("====================================")

    print(f"{'Stock':<10}{'Price':<12}{'Quantity':<12}{'Investment'}")
    print("-" * 50)

    total_investment = 0

    # Calculate individual and total investment
    for symbol, quantity in portfolio.items():

        price = stock_prices[symbol]
        investment_value = price * quantity

        total_investment += investment_value

        print(
            f"{symbol:<10}"
            f"${price:<11}"
            f"{quantity:<12}"
            f"${investment_value}"
        )

    print("-" * 50)
    print(f"Total Portfolio Investment: ${total_investment}")

    # Step 9: Ask whether the user wants to save the portfolio
    save_choice = input("\nDo you want to save the portfolio? (yes/no): ").strip().lower()

    if save_choice == "yes":

        # Save portfolio summary in a text file
        with open("portfolio.txt", "w") as file:

            file.write("STOCK PORTFOLIO SUMMARY\n")
            file.write("=======================\n\n")

            file.write(
                f"{'Stock':<10}{'Price':<12}{'Quantity':<12}{'Investment'}\n"
            )

            file.write("-" * 50 + "\n")

            for symbol, quantity in portfolio.items():

                price = stock_prices[symbol]
                investment_value = price * quantity

                file.write(
                    f"{symbol:<10}"
                    f"${price:<11}"
                    f"{quantity:<12}"
                    f"${investment_value}\n"
                )

            file.write("-" * 50 + "\n")
            file.write(f"Total Portfolio Investment: ${total_investment}\n")

        print("\nPortfolio saved successfully in portfolio.txt!")

    else:
        print("\nPortfolio was not saved.")

print("\nThank you for using Stock Portfolio Tracker!")
