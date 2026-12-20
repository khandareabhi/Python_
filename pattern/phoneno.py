import re

phone=input("Enter the phone number: ")

pattern=r'^[6-9]\d{9}$'
if(re.match(pattern,phone)):
 
    print("valid phone number")

else:
    print("invalid phone number")
