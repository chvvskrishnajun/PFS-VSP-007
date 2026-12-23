'''
Built-in Function-->Fuctions which are inbultin Python
abs(),any(),bin(),bool().....

dir(_builtns_)-->enumerate(),zip()
'''
details=['codegnan','saketh','Pfs-vsp-007']
'''
0:codegnan
1:saketh
2:Pfs-vsp-007
''''''
for i in details:
    print(details.index(i),':',i)

for i in range(len(details)):
    print(i,':',details[i])
'''
for i,j in enumerate(details,1):
    print(f'{i}:{j}')
'''''''''
#enumerate() will create a counter object for an iterable
#zip() will combine multiple iterables in to a single iterable

data = ['Ajay','sai','sanjay',]
marks=(20,20,24)
#place = ('Vizag','viwda','Hyd')
details = dict(zip(data,marks))#if  we take one more iterable it raises
#value error
print(deatils)

emais=input().split()
print(emails)
for email in emails:
    print(email.split('@')[1])
orders = list(map(int,input().split()))
print(orders)
''''''
#eval()-->you can take any input --->dict
salaries = eval(input("enter the salaries:"))
print(salaries)
print(type(salaries))
''''''''
print(int(4.56))
print(round(4.56))#round() it will round off to next decimals/nearest value
print(roud(4.567,2))
''''''
#function is termed as first class object
#recursive functions--> A  function calling it self where it makes the
#smaller problem is broken in to multiple times...
#depends on two cases --->base case (it indicates when to stop reursion)
#Recursion case (it makes the problem to be repeated)
#Suitable for trees structures,graph Traversal....
''''''
syntax:
def function():
    if base_condition:
        return
    function()#we write out recursive
function()
''''''
#Factorial Approach using Recursion

def factorial(n):
    """Recursive appraoach"""
    if n==0 or n==1:
        return 1
    elif n <0:
        return "No -ve values only +ve values to be accepted"
    else:
        return n*factorial(n-1)
n = int(input("Enter a valu:"))
print(factorial(n))
'''
#sum of natural numbers using recusive logic
#5-->15# 1+2+3+4+5
def add(n):
    """Recursive appraoach"""
    if n==0 or n==1:
        return 1
    elif n <0:
        return "No -ve values only +ve values to be accepted"
    else:
        return n+add(n-1)
n = int(input("enter a number"))
print(add(n))
'''
# task:build  a simple Choice chooser:
1-->Recursion logic facctorai
2-->Sum of natural numbers (recursion)
3-->bmi calculation
4-->Fibonacci series
5-->ATM Usecase
any other number ---> only enter 1-5
Q-->quit
'''

