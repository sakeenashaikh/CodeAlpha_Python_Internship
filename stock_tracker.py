# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

print("📈 Stock Portfolio Tracker")

stock = input("Enter Stock Name (AAPL/TSLA/GOOG/MSFT): ").upper()
quantity = int(input("Enter Quantity: "))

if stock in stock_prices:
    total = stock_prices[stock] * quantity

    print("\n------ Portfolio Summary ------")
    print("Stock :", stock)
    print("Price :", stock_prices[stock])
    print("Quantity :", quantity)
    print("Total Investment :", total)

    # Save result to file
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write(f"Stock: {stock}\n")
        file.write(f"Price: {stock_prices[stock]}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Total Investment: {total}\n")

    print("\n✅ Portfolio saved to portfolio.txt")

else:
    print("❌ Stock not found!")