# predefined stock prices
stock_prices={'AAPL':180,'TSLA':250,'GOOGLE':170,'AMAZON':190}

# user input
stock_name=input("Stock name: ").upper()
quantity=int(input("quantity: "))

# check whether stock name present in stock_prices or not
if stock_name in stock_prices:
    price=stock_prices[stock_name]

    total_investment=price*quantity # calculate total investment
    print("Total investment: ",total_investment)
else:
    print("Stock not found!")

