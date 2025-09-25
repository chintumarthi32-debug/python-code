
import array

numbers = array.array('i',[1,2,3,4,5])
print(numbers)


import array

floats = array.array('f',[1.1,2.2,3.3])
print(floats)

import array

nums = array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])

import array

nums = array.array('i',[10,20,30,40,50])
print(nums[1:4])
print(nums[::-1])


import array

nums = array.array('i',[1,2,3])
nums.append(4)
print(nums)

nums.insert(1,10)
print(nums)

nums.remove(10)
print(nums)



nums = array.array('i',[5,6,7,8])
print("first element",nums[0])
print("last element",nums[-1])

nums = array.array('i',[6,7,8,9,0])
print(nums[::-1])

nums = array.array('i',[3,4,5,6])
print(nums[::2])

nums = array.array('i',[2,3,4,6,7])
print(nums[2:5])

nums = array.array('i',[1,2,3,4,5])
print(nums[-1])

arr = array.array('i',[5,10,15,20,25,30])
slice_arr = arr[:4]
total = 0
for num in slice_arr:
    toatl += num  
    print("sliced array:",slice_arr)
    print("sum:",total)
    
numbers = array.array('i',[1,2,3,4,5,6,7,8])
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))