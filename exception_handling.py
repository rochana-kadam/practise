#* Write a Python program that accepts two numbers from the user and performs division. 
#* Handle the exception that occurs when the user tries to divide a number by zero using try and except

n1=int(input("enter number 1: "))
n2=int(input("enter number 2: "))

try:
    result=n1/n2
    print(result)
except ZeroDivisionError:
    print("number not divisible by zero")
