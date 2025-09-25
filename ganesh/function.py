def greet():
    print("welcome to python functions!")
greet()

def greet_user(name):
    print("hello,",name)
    greer_user("herro")
    
    
    
def add(a,b):
    print("sum is:",a+b)
add(5,10)


def introduce(name,age):
    print(f"my name is {name} and iam {age}years old")
introduce(age=29,name="hero")

def greet(name = 'guest'):
    print("hello,",name)
greet()
greet("ram")
    
    
#global variable
x = 100
def func():
    #local variable
    y=50
    print("inside function, x=",x)
    print("inside function,y=",y)
    
func()
print("out side function,x=",x)
