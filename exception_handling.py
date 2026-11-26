#* Write a Python program that accepts two numbers from the user and performs division. 
#* Handle the exception that occurs when the user tries to divide a number by zero using try and except

# n1=int(input("enter number 1: "))
# n2=int(input("enter number 2: "))

# try:
#     result=n1/n2
#     print(result)
# except ZeroDivisionError:
#     print("number not divisible by zero")

#* Write a program that accepts an integer from the user and prints its square. 
#* Handle invalid input using exception handling so the program doesn't crash.

# try:
#     no=int(input("enter number: "))
#     square=no**2
#     print(f"square of {no} = {square}")
# except ValueError:
#     print("invalid input")

#* Create a list of 10 integers. Accept an index from the user and display the element at that index. 
#* Handle invalid indexes using try and except.

# numbers=[1,2,3,4,5,6,7,8,9,10]
# try:
#     index=int(input("enter index: "))
#     print(numbers[index])
# except IndexError:
#     print("invalid index")
# except ValueError:
#     print("invalid input")

#* Write a Python program to accept a filename from the user and display its contents. 
#* If the file does not exist, handle the exception and display an appropriate message.

# filename=input("enter filename: ")
# try:
#     with open(filename,'r') as f:
#         content=f.read()
#         print(content)
# except FileNotFoundError:
#     print("file not found")

#* Accept marks from the user. If the marks are less than 0 or greater than 100, raise an exception using 
#* raise. Otherwise, display whether the student has passed or failed (passing marks: 40).

# try:
#     marks=int(input("enter marks"))
#     if marks <0 or marks >100:
#         raise ValueError("marks should be greater than zero and less than 100")

# except ValueError as e:
#     print(e)

# else:
#     if marks>=40:
#         print("passed")
#     else:
#         print("failed")

#* Create a simple banking program that accepts account balance and withdrawal amount. 
#* Raise an exception if the withdrawal amount is greater than the balance or is less than or equal to 
#* zero.
#* Handle the exception appropriately.

# try:
#     balance=int(input("enter account balance: "))
#     withdrawal_amt=int(input("enter withdrawal amount: "))

#     if withdrawal_amt>balance or withdrawal_amt<=0:
#         raise ValueError("withdrawal anount should be smaller than balance, greater than zero")

# except ValueError as e:
#     print(e)

# else:
#     print("withdrawal successful")

#* Write a program that accepts two numbers and divides them. Handle division by zero using except and 
#* display “Program execution completed” using finally, regardless of whether an exception occurs.

# try:
#     n1=int(input("enter number 1: "))
#     n2=int(input("enter number 2: "))
#     result=n1/n2
#     print(result)

# except ZeroDivisionError as e:
#     print(e)

# finally:
#     print("execution completed")

#* Accept a password from the user. Raise an exception if its length is less than 8 characters. 
#* Handle the exception and display an appropriate message.

# try: 
#     password=input("enter password: ")
#     if len(password)<8:
#         raise ValueError("password should be more than 8 chracters")

# except ValueError as e:
#     print(e)

# else:
#     print("correct")

