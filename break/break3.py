arr=[2,3,4,5,6,7,8,9]

target=int(input("Enter a number: ")) # get the input from the user

for i in arr: # get one one value from the arr list
    
    if(i==target):
        print("Found the target number: ",target) 
        break
else:
    print("Target number not found: ",target)
