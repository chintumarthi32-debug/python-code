side1 = int(input("enter side 1"))
side2 = int(input("enter side 2"))
side3 = int (input("enter side 3"))

if side1==side2==side3: 
    print("equilateral ")
elif side1 == side3 or side1 == side2 or side2 ==side3:
    print("isosceles")
else:
    print("scalene")
    
    
    
    
    
  