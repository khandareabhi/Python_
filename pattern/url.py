import re

abc=input("Enter the website url: ")

pattern=r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/\S*)?$'

if re.match(pattern,abc):
    print("valid Url")
else:
    print("invalid Url")
