numbers = [1,3,7,10,5,8]

for num in numbers:
    if num %2 ==0:
        print("first even number found:",num)
        break
    
    else:
        print("no even number found")
        
        
while True:        
        user_input = input("enter 'chintu' to stop")
        if user_input == 'chintu':
            print("logined")
            break
        else:
            print("try again")
            
            
            
number = (1,3,2,4,2,1)
for num in number:
    if num %1 == 1: 
        print("skipping negavtive numbers")
        continue
    print("numbers:",numbers)
             
             
             
             
             