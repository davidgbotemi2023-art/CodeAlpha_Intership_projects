stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420
}

portfolio = {}
total = 0

print("Welcome to Stock Portfolio Tracker")
print("Available stocks:", stocks)

while True:
    stock = input("Enter stock name or DONE to finish: ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        quantity = int(input("Enter quantity: "))

        if quantity > 0:
            portfolio[stock] = portfolio.get(stock, 0) + quantity
            total += stocks[stock] * quantity

            print(f"You bought {quantity} units of {stock}.")
            print(f"Total investment: ${total}")
        else:
            print("Enter a valid quantity.")
    else:
        print("Stock not available. Try again.")

print("\nYour Stock Portfolio:")

for stock in portfolio:
    print(f"{stock}: {portfolio[stock]} units")

print(f"Total investment: ${total}")
print("Thank you for using Stock Portfolio Tracker!")
