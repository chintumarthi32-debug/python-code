num1 = int(input("enter the val1:"))
num2 = int(input("enter the val2:"))
def mul(a,b):
    print("mul is:",a*b)
mul(num1,num2)


#odd even        
num = int(input("enter a number:"))
def check_even_odd(number):
    if number%2==0:
        print("even")
    else:
        print("odd")
check_even_odd(num)

n1 = int(input("enter a number"))
def factorial(n):
    result = 1
    for i in range(1,n+1):
        result*=i
    return result
print(factorial(n1)) 
   
   
#largest of three
a = int(input("enter first number:"))
b = int(input("enter second number:"))
c = int(input("enter third number:"))

def largest_of_three(a,b,c):
    if a>b and a>=c:
        return a 
    elif b>a and b>=c:
        return b
    else:
        return c
print(largest_of_three(a,b,c))
    
#reverse string
str=input("enter string")

def reverse_string(s):
    return s[::-1]
print(reverse_string(str))

#vowels
def count_vowels(word):
    vowels = "aeiouAEIOU"
    count = 0
    for char in word:
        if char in vowels:
            count +=1
    return count
print(count_vowels("programming"))


num1 = int(input("enter first no :"))
num2 = int(input("enetr second no :"))

print("addition:", num1+num2)
print("subtract:", num1-num2)
print("multiply:", num1*num2)
print("divide:",num/num2)
print("power:",num1**num2)





        