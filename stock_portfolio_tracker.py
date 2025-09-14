stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}
portfolio = {}
print(" Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print(" Stock not available! Choose from:", ", ".join(stock_prices.keys()))
        continue
    try:
        qty = int(input(f"Enter quantity of {stock}: "))
    except ValueError:
        print(" Please enter a valid number!")
        continue
    portfolio[stock] = portfolio.get(stock, 0) + qty
total_investment = 0
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")
print("\n Total Investment Value:", total_investment)
# Option to save in file
save = input("Do you want to save portfolio in a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio.csv", "w") as file:
        file.write("Stock,Quantity,Price,Value\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock},{qty},{price},{value}\n")
        file.write(f"Total,,,{total_investment}\n")
    print(" Portfolio saved as portfolio.csv")
