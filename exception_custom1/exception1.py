
class AgeinvalidError(Exception):
    pass

def validate_age(age): # use user defined functions 
    if age<0:
        raise AgeinvalidError("Age cannnot be negative")
        
    elif age>0:
        print("Age is valid",age)

try:
    age = int(input("Enter your age: ")) #try use ther exception handling use there
    validate_age(age)
    
except AgeinvalidError as e: # exception handling use as a exception there 
    print("Error: ",e)

