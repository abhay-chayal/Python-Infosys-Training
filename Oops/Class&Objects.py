class student:
    def __init__(self,name):
        self.name=name
    def show(self):
        print("Hii",self.name)

s1= student("Abhay")
s1.show()

print()
print('---------------------------------------------------')
print()

class car:
    def __init__(self,brand,color):
        self.brand=brand
        self.color=color
    def show(self):
        print("Your Car brand : ",self.brand)
        print("Your Car color : ",self.color)


c1=car('Toyota','White')
c1.show()

print()
print('---------------------------------------------------')
print()
print('Problem : Create an object Tarzan from class human with display_info() function :')
class human:
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender
    def display_info(self):
        print('Name : ',self.name)
        print('Age : ',self.age)
        print('Gender : ',self.gender)
tarzan= human('Tarzan',34,'Male')
tarzan.display_info()


print()
print('---------------------------------------------------')
print()
print('Problem :')

class car_details:
    def __init__(self,model,brand,fuel_type,price):
        self.model=model
        self.brand=brand
        self.fuel_type=fuel_type
        self.price=price
    def discount(self):
        new=self.price*0.9
        self.price=new
    def show(self):
        print(f'Price of {self.model}({self.fuel_type}) by {self.brand} is ${self.price}')

c1= car_details('Hilux','Toyota','Diesel',71999.1)
print(f'Before discount : {c1.show()}')
c1.discount()
print(f'After discount : {c1.show()}')


