arr=[1,2,3,5,6,8,7]

print(type(arr)) # return the type 

for i in arr:
    if(i==2): # break the condition in 2
        continue
    
    if(i==4):
        break
    
    print(i)
