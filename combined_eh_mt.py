#* Create two threads. One thread performs addition of two numbers, while the other performs division. 
#* Handle division by zero using exception handling. The main thread should wait for both threads to 
#* complete.

n1=int(input("enter number 1: "))
n2=int(input("enter number 2: "))
try:
    