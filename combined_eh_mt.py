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

# import threading
# import time

# try:
#     s1=int(input("enter starting number for range 1:  "))
#     e1=int(input("enter ending number for range 1:  "))

#     s2=int(input("enter starting number for range 2:  "))
#     e2=int(input("enter ending number for range 2:  "))

#     if s1>e1 or s2>e2:
#         raise ValueError("starting range number cannot be greater than ending range number")

# except ValueError as e:
#     print(e)

# else:
#     def task1(st1,en1):
#         result=0
#         for i in range(st1,en1+1):
#             result+=i

#         print(f"sum of numbers from {st1} to {en1}= {result}")

#     t1=threading.Thread(target=task1, args=(s1,e1))
#     t2=threading.Thread(target=task1, args=(s2,e2))

#     t1.start()
#     t2.start()

#     t1.join()
#     t2.join()

#     print("program execution completed")

#* Create a thread that simulates booking a ticket. Accept the number of tickets requested from the user.
#* Raise an exception if the number requested is less than 1 or greater than 5. Use sleep() to simulate 
#* processing and join() to wait for the booking thread to finish.

# import threading
# import time

# try:
#     no_of_tickets=int(input("enter number of tickets: "))
#     if no_of_tickets<1 or no_of_tickets>5:
#         raise ValueError ("number of tickets should be greater than 5 or less than 1")

# except ValueError as e:
#     print(e)

# else:
#     def booking(num):
#         print("booking in progress....")
#         time.sleep(3)
#         print(f"{num} tickets booked successfully")

#     t1=threading.Thread(target=booking, args=(no_of_tickets,))
#     t1.start()

#     t1.join()

#     print("booking process completed")

#* Create three threads representing three tasks: “Downloading File”, “Processing Data”, and 
#* “Saving Results”. Each thread should display its task name, wait for 2 seconds using sleep(), 
#* and then display task completion. Use join() to make the main program wait until all tasks are 
#* complete.

import threading
import time

def task(name):
    print(f"{name} started")
    time.sleep(2)
    print(f"{name} completion")

t1=threading.Thread(target=task, args=("Downloading File",))
t2=threading.Thread(target=task, args=("Processing Data",))
t3=threading.Thread(target=task, args=("Saving Results",))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("all tasks executed")