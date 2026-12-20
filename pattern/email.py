
import re

email=input("Enter the value: ")

pattern=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if re.match(pattern,email):
    print("valid")
else:
    print("invalid")
