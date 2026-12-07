# Understanding Nested functions working flow
def detail():
    print("Details of the Admin:-")
    def name():
        print('Name : Abhay Chayal')
        print('Adress : Sri Ganganagar')
    name()
detail()
