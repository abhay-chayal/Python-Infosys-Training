stock_prices={
    'company':'Apple',                      # creating a dictionary  with key-value pairs
    'price': 453
}

stock_prices['status']='live'
stock_prices['Regulating_Body']='NSE'
stock_prices['Prev_prices']=[367,390,398,419,436]      #list as a value of a key

print(stock_prices)

# accessing value of the key
stock_prices['price']=454     #  access and update

print(stock_prices)

print(f"updated price = {stock_prices['price']}")  

print(type(stock_prices))  # object type

