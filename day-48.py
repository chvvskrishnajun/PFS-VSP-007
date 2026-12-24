'''
encapsulation,inheritance,polymorohism
abstracction-->it is process of hiding unnecessary and only
showing required deatils...It is mainly used in modules by taking
help of built-in module-->abc module -->ABC class
It is separates what an objects does from how it does,making large
codebases easier to understand,maintain and scale....

#instagram let us take scenario of instagram-->Uplaoad Photo Video
#make reel....
'''
import abc
#print(dir(abc))
from abc import ABC,abstractmethod
'''
class Content():
    @abstractmethod
    def upload(self):
        pass
class Photo(Content):
    def upload(self):
        print(f'Photo is UPloading')
        print(f'Compressing photo')
        print(f'uploaded Photo with captions')
class Video(Content):
    def upload(self):
        print(f'video is uploaded')
        print(f'Encoding the video')
        print(f'video is comperssed without losing quality and uploaded')
contents=[Photo(),Video()]
for content in contents:
    content.upload()
    
it ensure all types follow same structure

class Content(ABC):
    @abstractmethod
    def upload(self):
        pass
class Photo(Content):
    def upload(self):
        print(f'Photo is UPloading')
        print(f'Compressing photo')
        print(f'uploaded Photo with captions')
class Video(Content):
    def upload(self):
        print(f'video is uploaded')
        print(f'Encoding the video')
        print(f'video is comperssed without losing quality and uploaded')'''
'''contents=Photo()
contents.upload'''

#payment scenario
from abc import ABC,abstractmethod
class PaymentProcessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass #subclass must define different payment options
    def receipt(self,amount):
        print(f'Processed Payment of {amount})')

class UPIPayment(PaymentProcessor):
    def pay(self,amount):
        print(f'COnnecting to upi gateway for amount{amount}....')
        self.receipt(amount)
class Cardpayment(PaymentProcessor):
    def pay(self,amount):
        print(f'authorizing Card for {amount}')
        self.receipt(amount)
upi=UPIPayment()
upi.pay(1000)
card=Cardpayment()
card.pay(5500)

#Abstraction-->Hides implementation functionality and shows only relevan
#what the objects does
#encapsulation-->bundles the data and methods together while
#restricting direct access....-->How the datacontent.upload()




