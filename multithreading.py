#* Create two threads: Thread 1 prints numbers from 1 to 10, while Thread 2 prints numbers from 11 to 20. 
#* Use join() to ensure both threads complete their execution before the main program prints 
#* “All threads completed”.

# import threading
# import time

# def task1():
#     for i in range (1,11):
#         print(i, end=" ")
#         time.sleep(1)

# def task2():
#     for i in range (11,21):
#         print(i, end=" ")
#         time.sleep(1)

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("all threads completed")

#* Create two threads. One thread prints even numbers from 2 to 20, while the other prints odd numbers 
#* from 1 to 19. Use join() to ensure the main thread waits for both.

# import threading
# import time

# def task1():
#     for i in range(2,20):
#         if i%2==0:
#             print(i,end=" ")
#             time.sleep(1)

# def task2():
#     for i in range(1,19):
#         if i%2!=0:
#             print(i,end=" ")
#             time.sleep(1)

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("all threards completed")

#* Create two threads to print the multiplication tables of 5 and 7 respectively. 
#* Use sleep() to introduce a delay of 1 second between each multiplication.

import threading
import time

def task1():
    for i in range(1,11):
        print(f"5 * {i} = {5*i}")
        time.sleep(1)

def task2():
    for i in range(1,11):
        print(f"7 * {i} = {7*i}")
        time.sleep(1)

t1=threading.Thread(target=task1)
t2=threading.Thread(target=task2)

t1.start()
t2.start()
