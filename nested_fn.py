# Understanding Nested functions working flow
def detail():
    print("Details of the Admin:-")
    def name():
        print('Name : Abhay Chayal')
        print('Adress : Sri Ganganagar')
    name()
detail()

# Q1
print("Q1- Easy")


# Q2
print("Q2- Medium")
total =0
def add(n):
    global total
    total += n
add(5)
print(total)


# Q3
print("Q3- Hard")
def outer():
    n=1
    def inner():
        nonlocal n
        n=n+3
    inner()
    inner()
    return n
print(outer())

