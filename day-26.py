'''
Functions Functions are termed as First class object...

Anonymous Fuctions : An Anonymous Function is a nameless function,we lambda keyword to use it...

They are generally used for short simple,operations can be written in a single are also termed as lambda Fuctions..they are
generally used with filter (),map() and reduce()

syntax : lambda arguments(s):expression
#create a function to get the area of rectagle
'''
'''
def rectangle(l,b):
    """Area of reactangle"""
    return l*b
print(rectangle(7,5))

area = lambda l,b:l*b
print(f'aera of rectangle is {area(7,5)}')

def square(number):
    """square of the numbers"""
    return number**2
number=int(input())
square = lambda number : number**2
print(f'Square of {number} is {square(number)}')
#find maximum number of two numbers

def maximum(a,b):
    """maximum logic """
    return a if a>b else b
print(maximum(10,35))
#no parametesrs in lambda
greet =lambda :"welecome to vizag"
print(greet())
'''
#filter() used to select elements from the an iterable based on a condition
#only the elements that satisfy the condition are retutrned

#filter (function,iterable)

def even(numbers):
    """ even or odd"""
    even_list=[]
    for num in numbers:
        if num%2==0:
            even_list.append(num)
    return even_list

print(even(numbers))


reslut =list(filter(lambda num:num%2==0,numbers))
print(result)

odd_result = list(filter(lambda num:num%2!=0,numbers))
print(odd_result)

prices=[500,600,1200,800,900]

result=list(filter(lambda price:price>700,price))
print(result)

#map() appiles transfromation to every element in a collection
map(function,*iterables)

scores =[15,20,19,23]
result = Lsit(map(lambda new_score:new_score+1,scores))
print(reult)

prices = [1000,5000,4500]
final_price = list(map(lambda price:price+(price*018),prices)
print(final_price)

#cal length of the objects in a collection
subjects =['python','sql',aptitude','softskills']
result=list(map(lambda word:len(word),subects))
print(result)
                



















