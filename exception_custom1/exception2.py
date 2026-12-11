 try:
    age=int(input("Enter your age in that: "))

# age get the input from user
    if age<0:
        raise ValueError("Age cannot be negative")
    elif age>0:
        print("Age is valid",age)

except ValueError as e: # ValueError is used their 
    print("Error: ",e)

except Exception as e: #Exception is used their
    print("An unexpected error occurred: ", e)
