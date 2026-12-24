'''
oop-->object oriented programing it is a pradigm that organizes software design
arroun objects rather than functions and logic...
an object is an entity which consits of
--->Attributes(Data)--->properties or charactersicts of the object
--->Methods (bheviour):Fuctions or actions that object can preform
OOP focuses on creating reusable,Scalable,modular and maintainable
code...
A class is a blue print of an object
Features of oop--->Encapsulation,Inheritance,Polymorohism and abstraction.....
'''
'''
syntax:
class Class_Name:
    """Doc String"""
    attributes(variables)
    .........
    .........
    def fname(self):#behaviour
        .......
        .......
        ....
obj=Class_Name()
'''
'''
#wooden chair --->chair as object,class(blueprint which includes
#complete dimensions),carpenter-->User,mateials,Wood--->memory

#ecomerce Platform-->Mobiles,laptops-->price,features,reviews,
#We define methods--->features(),price(),reviews()

#ecommerce products Class

class Product:
    """Product class with attributes and methods"""
    name="Laptop"
    price=18000
    quantity= 10
    #Method(Functions)
    def display(self):
        print(f'Product name is{self.name},price is {self.price} and \
                Quantity is {self.quantity}')
#An object is an instance of an class
product1=Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
product2=Product()
product2.display()#result is same as we have taken class variables
#modifying attributes
product2.name="Iphone"
product2.price=55000
product2.quantity=2
product2.display()

class Product:
    """Usage of class with attributes"""
    platform ="Amazon"#class
    def store_products(self,name,price):
        self.name=name
        self.price=price
    def display_products(self):
        print(f'Product Name is {self.name}')
        print(f'Procuct price is {self.price}')
Mobiles = Product()
print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
'''
'''
# understand the usage of constructor,different types of
#methods--->Instance,class and static methods...
#usage students:
class Students:
    """Student details of psf-vsp-007 batch"""
    batch = "pfs-vsp-007"
    def student_details(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Student name is {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')
#create an object
st1=Students()
print(f'Student belongs to {st1.batch}')
st1.student_details("sanju",21,"vizag")
print(st1.age,st1.place,st1.name)
st1.display_details()
print(st1.__dict__)
#A constructor-is used to automatically initialize and object's
#attributes and set up its initia state the moment it is created
#from the class-->we are gonna use by ___init__()
#to have running automatic setup tasks,reducting repetatvi code..
class Students:
    """Student details of psf-vsp-007 batch"""
    batch = "pfs-vsp-007"
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Student name is {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')
#create an object
st1=Students("chvvsk",22,"vizag")
print(st1.name,st1.age,st1.batch)
st1.display_details()
#type of methods-->Instance methods
#instance methods work with instance att
class BankAccount:
    """Understand the usage Instance methods"""
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    #Instance Method
    def deposit(self,amount):
        if amount<=0:
            raise ValueError("deposit cannot be negative")
        self.balance+=amount
    def withdraw(self,amount):
        if amount <=0:
            raise ValueError("withdrawl must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient Funds")
        self.balance-=amount
    def summary(self):
        return f'{self.owner}:{self.balance}'
user1= BankAccount("chvvsk",2000)
print(user1.summary())
user1.deposit(100)
print(user1.summary())
print(user1.withdraw(2000))
print(user1.summary())

#classMethods-->we need to use @classmethod,work with
#class attributes using cls.It is bounded to the class ratherthan
#instance,we use cls as its first parameter...
class Product:
    discount = 10# class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount=new_discount
print(Product.discount)
Product.set_discount(15)
print(Product.discount)
#Static methods-->it is function placed inside a class
#for organization that recives neither self not cls automatically
#plain module level function,it is mainly used for format and rule
#checks,small calculations-->@staticmethod

class Product:
    @staticmethod
    def is_expensive(price):
        return price >=30000
print(Product.is_expensive(20000))
print(Product.is_expensive(50000))
'''
class Product:
    discount=5
    def __init__(self,name,price,quantity):
        self.name = name
        self.price= price
        self.quantity=quantity
    def Update_discount(cls,new_discount):
        """Class method:UPdate discount for all products"""
        cls.discount=new_discount
    @staticmethod
    def is_available(quantity):
        """static Method:checks if product is available"""
        return quantity > 0
#creating Product instances
p1=Product("laptop",50000,10)
print(p1.__dict__)
#apply discount
#p1.Update_discount(15)
#print(p1.price)
print(p1.__dict__)
#update discount
p1.Update_discount(20)
print(p1.discount)






