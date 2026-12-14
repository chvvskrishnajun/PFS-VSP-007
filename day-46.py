
'''#class supercalss  constuctor with arguments
class Father:
    """Father class will have some property vale"""
    def __init__(self,fproperty):
        self.fproperty=fproperty
    def father_property(self):
        print(f'father property is {self.fproperty}')
class Kid(Father):
    def __init__(self,kproperty,fproperty):
        self.kproperty=kproperty
        super().__init__(fproperty)
    def kid_property(self):
        print(f'Kid own property is {self.kproperty}')
        print(f'kid final property is \
              {self.kproperty+self.fproperty}')
data=Kid(50000,1000000)
data.kid_property()
data.father_property()

#calling method overiding-->what if parent class and
#child has same instance method names,now it override so it avoi
#we can either change the mehtod name or use (super().method()

#Area Calculation

class Square:
    """suare"""
    def __init__(self,x):
        self.x=x
    def area(self):
        print(f'Area of suare is {self.x*self.x}')
class rectangle(Square):
    """rectangle"""
    def __init__(self,x,y):
        super(). __init__(x)
        self.y=y
    def area(self):
        print(f'area of rectangle i {self.x*self.y}')
        super().area()
        
f=rectangle(7,5)
f.area()# in this case parent class method is overriden so we use super()

x,y=map(float,input().split(","))
result=rectangle(x,y)
result.area()
'''
#multiple Inheritance-->one child class acquaring properties from
#multiple parent classes...
'''
class baseclass1:
    pass
class baseclass2:
    pass
class baseclass3:
    pass
class baseclass4:
    pass

#whatsapp Scenario:

class Users:
    """users"""
    def send_message(self):
        print("sending message")

class Notifications:
    """user sending notifications"""
    def notification(self):
        print("notification sent")

class PremiumUsers(Users,Notifications):
    """premium"""
    def premium(self):
        print("accessing premium features")
u1=PremiumUsers()
u1.send_message()
u1.notification()
u1.premium()

#multilevel-->one class acquaries properties from another class in level by
#level
class GrandParent:
    pass
class Parent(GrandParent):
    pass
class child(Parent):
    pass
'''
class Users:
    def make_calls(self):
        print("making video calls")
class BusinessUsers(Users):
    def create_catlog(self):
        print("display catalog")
class VerifiedBusinessUsers(BusinessUsers):
    def verification_badge(self):
        print("bulk tick verified")
u1=VerifiedBusinessUsers()
u1.make_calls()
u1.create_catlog()
u1.verification_badge()
u2=BusinessUsers()
u2.create_catlog()
u2.make_calls()




