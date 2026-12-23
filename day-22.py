'''
#variable length arguments-->
# in above case we use * to pack the  values into a tuple
a,b,c=2,4,-6
print(a,b,c)
a,*b,c=2,4,5,6,65,12,-12
print(a)
print(c)
print(b)#in this case all values are stored into list
*#a,*b,*c=2,4,5,6,65,12,-12#multiple expressions are not allowed...
#print(a)
#print(b)
#print(C)#syntax error
''''''
a,*b,c=(2,4,5),6,65,6,-12
print(a)
print(b)
print(c)
''''''
#find the sum of values
def add(*a):
    """usage of variable length aruguments"""
    print(a)
    print(type(a))
    result=0
    for value in a:
        if type(value)in (int,float):
            result= result+value
            print(result)
#add      
add(1,2,3,4,5)
print(add(1,2,4,-2,'codegnan',2,12,'saketh'))

#what if we accept  group  of  values
d=list(map(int,input().split()))
print(d)
print(add(*d))
'''
def order_pizza(size,*toppings):
    """usage of *args"""
    print(f'Size of pizza is {size}')
    print(f"Toppings:{toppings}")
    for  topping in toppings:
        print(f'topping added :{topping}')
order_pizza("large","onions","paneer","capisium","olives","mushroom")




 
