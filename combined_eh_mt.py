#* Create two threads. One thread performs addition of two numbers, while the other performs division. 
#* Handle division by zero using exception handling. The main thread should wait for both threads to 
#* complete.

# import threading
# import time

# n1=int(input("enter number 1: "))
# n2=int(input("enter number 2: "))
# try:
#     if n2==0:
#         raise ZeroDivisionError ("division by zero")

# except ZeroDivisionError as e:
#     print(e)

# else:
#     def addition(num1,num2):
#         print(f"{num1} + {num2} = {num1+num2}")
#         time.sleep(1)

#     def division(num1,num2):
#         print(f"{num1} / {num2} = {num1/num2}")
#         time.sleep(1)

#     t1=threading.Thread(target=addition, args=(n1,n2))
#     t2=threading.Thread(target=division, args=(n1,n2))

#     t1.start()
#     t2.start()

#     t1.join()
#     t2.join()

#     print("program execution completed")

#* Create two threads to calculate the sum of numbers in two different ranges. 
#* Accept the ranges from the user and handle invalid input using try and except.

import threading
import time

try:
    s1=int(input("enter starting number for range 1:  "))
    e1=int(input("enter ending number for range 1:  "))

    s2=int(input("enter starting number for range 2:  "))
    e2=int(input("enter ending number for range 2:  "))

    if s1>e1 or s2>e2:
        raise ValueError("starting range number cannot be greater than ending range number")

except ValueError as e:
    print(e)

else:
    def task1(st1,en1):
        result=0
        for i in range(st1,en1+1):
            result+=i

        print(f"sum of numbers from {st1} to {en1}= {result}")

    t1=threading.Thread(target=task1, args=(s1,e1))
    t2=threading.Thread(target=task1, args=(s2,e2))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("program execution completed")
    
