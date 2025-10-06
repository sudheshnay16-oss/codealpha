def stock_tracker():
    stock_prices = {
        'AAPL': 150.0,
        'GOOGL': 2800.0,
        'TSLA': 750.0,
        'AMZN': 3300.0,
        'MSFT': 300.0
    }

    print("Available stocks and their prices:")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

    total_investment = 0.0

    while True:
        stock = input("Enter stock symbol to invest in (or type 'done' to finish): ").upper()
        if stock == 'DONE':
            break

        if stock not in stock_prices:
            print("Stock not found. Please choose from the available stocks.")
            continue

        try:
            quantity = int(input(f"How many shares of {stock} do you want to buy? "))
            if quantity <= 0:
                print("Please enter a positive integer for quantity.")
                continue
        except ValueError:
            print("Invalid input for quantity. Please enter an integer.")
            continue

        investment = stock_prices[stock] * quantity
        total_investment += investment
        print(f"Added {quantity} shares of {stock} at ${stock_prices[stock]} each. Investment: ${investment:.2f}")

    print(f"\nTotal investment: ${total_investment:.2f}")

if __name__ == "__main__":
    stock_tracker()
