#for loops
nums = [1, 2, 3, 4, 5]
for num in nums:
    if num == 3:
        print('Found!')
        break   #NOTE: 'break' keyword breaks out of the loop
    print(num)

for num in nums:
    if num == 3:
        print('Found!')
        continue   #NOTE: 'continue' keyword skips to the next iteration
    print(num)

for num in nums:
    for letter in 'abc':   #loop inside loop
        print(num, letter)

for i in range(10):   #NOTE: range() is an in-built function for going through a loop, certain no. of times
    print(i)

#NOTE: to start from '1', we write range(1, 11) ---> this means it will start from '1', but '11' because last value is not inclusive
    
#--------------------------------------------------------------------------------------------------------------------
    
#while loops
x = 0
while x <= 10:
    print(x)
    x+=1   #NOTE: x++ or x-- does not exist in py