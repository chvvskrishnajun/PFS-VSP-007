#pollymorohism-->polymeans many,morph-->forms

#methods overlaoding,method overridinig,operator overloading...
#hotstar-->free user,premium User,VIp User
'''

class Hotstar:
    """basic example to understand polymorphism"""
    def watch(self):
        print(f'welcome to hotstar home page...Content Loading')
    def watch(Self,movie):
        self.movie=movie
        print(f'loaded Hotstar and watching{self.movie}')
user=Hotstar()
user.watch("LOki")

#now we extend above method overloading case with default arguments
class Hotstar:
    """MOL with default arguments"""
    def watch(self,movie=None):
        self.movie=movie
        if self.movie==None:
            print(f'welcome to Hoststar Home page....content loading')
        else:
            print(f'Watching {self.movie}')
user1=Hotstar()
user1.watch()
user1.watch("Loki")
#method oveloading with variable length arguments usage
class Hotstar:
    """ vargs"""
    def add_to_watchlist(self,*movies):
        print(f'movies added...')
        for movie in movies:
            print(f'user watching {movie}')
user=Hotstar()
user.add_to_watchlist("leo","vikram","raajasaab","itlu arjuna")

#method overloading with type of arguments usage

class Hotstar:
    """checking the type of arguments usage"""
    def movie_list(self,content):
        if isinstance(content,str):
            print(f'wathing{content}')
        elif isinstance(content,list):
            print(f'movies added')
            for movie in content:
                print(movie)
u1=Hotstar()
u1.movie_list("vikram")
data=["leo","vikram","raajasaab","itlu arjuna"]
u1.movie_list(data)
#above cases -->method overriding(compile time polymorphism)
#method overiding-->Iheritance case (As when child class and
#parent class posses the same method name where

class Freeusers:
    def watch(self):
        print(f'watching Free content with Advertisements')
class VIP_User(Freeusers):
    def watch(self):
        print(f'watching premium content without Advertisements')

class Premium_User(Freeusers):
    def watch(self):
        print(f'watchig live Content and premium Movies')
u1=Freeusers()
u1.watch()
u2=VIP_User()
u2.watch()
u3=Premium_User()
u3.watch()

#different objects with same method exhibiting different behaviour
#if you want to access parent class method also instead of overriding
#super()
class Freeusers:
    def watch(self):
        print(f'watching Free content with Advertisements')
class VIP_User(Freeusers):
    def watch(self):
        super().watch()
        print(f'watching premium content without Advertisements')

class Premium_User(Freeusers):
    def watch(self):
        super.watch()
        print(f'watchig live Content and premium Movies')
u1=VIP_User()
#u1.watch()
u2=Premium_User()
u2.watch()

#if you can transfrom the above hierarchical to Multilevel
#premium User get all acess....
#operator overloading -->+,-,*,/
#magic Methods/Dunder menthods


a="codegnan is in vizag"
print(a)
print(a.__str__())

a=[1,2,3,4];b=[3,4,5]
print(a+b)
print(a.__add__(b))
'''
class WatchHistory:
    def __init__(self,hours):
        self.hours=hours
    def __add__(self,other):
        return self.hours+other.hours
    def new(self):
        return f'Watching content for {self.hours}hours'
u1=WatchHistory(100)
u2=WatchHistory(50)
print(u1.hours+u2.hours)

u1=WatchHistory(100)
u2=WatchHistory(50)
print(u1+u2)
print(u1.new(),u2.new())



