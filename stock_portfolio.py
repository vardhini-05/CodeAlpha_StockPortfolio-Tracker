# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "AMZN": 130,
    "MSFT": 320
}

total = 0

# Number of stocks
n = int(input("Enter the number of stocks: "))

# Get stock details
for i in range(n):
    stock = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if stock in stock_prices:
        investment = stock_prices[stock] * quantity
        total += investment
    else:
        print("Stock not found!")

# Display total investment
print("\nTotal Investment Value =", total)

# Save result to a text file (Optional)
file = open("result.txt", "w")
file.write("Total Investment Value = " + str(total))
file.close()

print("Result saved in result.txt")