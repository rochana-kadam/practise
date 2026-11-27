#* Create two threads. One thread performs addition of two numbers, while the other performs division. 
#* Handle division by zero using exception handling. The main thread should wait for both threads to 
#* complete.

import threading
import time

n1=int(input("enter number 1: "))
n2=int(input("enter number 2: "))
try:
    if n2==0:
        raise ZeroDivisionError ("division by zero")

except ZeroDivisionError as e:
    print(e)

else:
    def addition(num1,num2):
        print(f"{num1} + {num2} = {num1+num2}")
        time.sleep(1)

    def division(num1,num2):
        print(f"{num1} / {num2} = {num1/num2}")
        time.sleep(1)

    t1=threading.Thread(target=addition, args=(n1,n2))
    t2=threading.Thread(target=division, args=(n1,n2))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("program execution completed")