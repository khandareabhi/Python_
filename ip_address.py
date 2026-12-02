import socket

website=input("Enter the website: ")


ip=socket.gethostbyname(website)# socket important use ther method

print("Ip address: ",website ,": ",ip)# print he website ip addr particular 
