'''def update(number):
    """pass by value usage"""
    return number * 3
    #print("Inside Function :",number)
number=20
print(update(number))
print(update(25))
'''
#pass by reference--->when mutable objetcs(list,sets,dict)are passed into
#the function,changes in side the function affect the orginal object...
'''
def update(items):
    """We Will assume items as list"""
    items.append("laptop")
cart=["mobile","watch"]
#print(update(cart))#returns None
update(cart)
print(cart)#orginal lsit changes
''''''
#dictionary Usage --->Updating profile
def update(profile):
    """usage of dict"""
    profile['branch']="vizag"
students={'names':['sanjay','akash']}
psf_students ={'batches':['pfs-vsp-007','pfs-vsp-006']
              'subjects':['python','mysql','aptitude']}
update(students)
print(students)
update(pfs_students)
'''
'''
#buit-in function--->functions whcih are inbuilt in python
#print(),len(),min()max(),sorted(),int(),float(),bool(),complex(),str(),
#list(),tuple(),set(),dict(),input(),eval(),help())

print(dir('__builtins__'))
print(dir(__builtins__))

#print(dir())
#print(dir(_builtings_))#retuens list of  builtin functions and errors
#print(help(print))
#print(help(len))

#abs(),chr(),ord()
print(abs(-34))
print(chr(67))
print(ord('@'))#returns the ascii value
data=[24,56,78,0]
print(any(data))
print(all(data))
#print(all(None))
'''
print(help(enumerate))

data=["akash","ajay","sanjay"]
c=dict(enumerate(data))#by default it creates a counter object
print(c)

d=dict(enumerate(data,1))
print(d)
#zip-->it combines multiple collections in to a single collection
data=["sanjay","akash","vijay","ajay","bharath"]
marks=[25,20,23,21,18]
f=dict(zip(data,marks))#zip checks for length matching
print(f)
