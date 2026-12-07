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


print(stock_prices.items())                      #  getting all the key and values altogether.
print(stock_prices.values())                      #  getting all the  values altogether.
print(stock_prices.keys())                      #  getting all the keys altogether.

list_conv=list(stock_prices)
print("list : " ,list_conv)     #type conversion to list

stock={'a':2,'b':4}
print(stock)
stock.clear()                   #  to clear a dict
print(stock)

print()
print()
print()
print()
print()

#Exercise : 
str =  "A futures contract is a derivative but the futures exchanges doesn't call them derivatives they call them futures"
lis= str.split()
print(lis)
print()
print()
freq={}
for l in lis:
    if l in freq:
        freq[l]+=1
    else:
        freq[l]=1

print(freq)

