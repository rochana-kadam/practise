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

# import threading
# import time

# def task1():
#     for i in range(1,11):
#         print(f"5 * {i} = {5*i}")
#         time.sleep(1)

# def task2():
#     for i in range(1,11):
#         print(f"7 * {i} = {7*i}")
#         time.sleep(1)

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

#* Create a thread that prints numbers from 10 down to 1, pausing for 1 second after each number using 
#* sleep(). Once the thread finishes, print “Time’s up!” from the main thread using join().

# import threading
# import time

# def countdown_timer():
#     for i in range(10,0,-1):
#         print(i)
#         time.sleep(1)

# t1=threading.Thread(target=countdown_timer)
# t1.start()

# t1.join()
# print("time's up!")

#* Create two threads: Thread 1 prints the names of five students, and Thread 2 prints the marks of those 
#* five students. Use sleep() to introduce a delay between printing each item and join() to wait for both 
#* threads.

# import threading
# import time

# def task1():
#     students=['Tom','Raj','Jerry','Tina','Mina']
#     for student in students:
#         print(f"{student}: ",end=" ")
#         time.sleep(1)

# def task2():
#     marks=[85,93,67,55,78]
#     for mark in marks:
#         print(f"{mark}")
#         time.sleep(1)

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("students marks displayed")

#* Create two threads, each printing a different message five times. Use join() on the first thread before 
#* starting the second thread so that the second thread begins only after the first thread finishes.

# import threading
# import time

# def task1():
#     for i in range(5):
#         print("thread 1 running")
#         time.sleep(1)

# def task2():
#     for i in range(5):
#         print("thread 2 running")
#         time.sleep(1)

# t1=threading.Thread(target=task1)
# t2=threading.Thread(target=task2)

# t1.start()
# t1.join()

# t2.start()
# t2.join()

# print("all threads executed")
