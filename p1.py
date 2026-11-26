#* Write a function that accepts any number of integers and returns the count of positive, negative, and 
#* zero values

# def pos_neg_zero(*args):
#     pos=0
#     neg=0
#     zero=0
#     for i in args:
#         if i>0:
#             pos+=1
#         elif i<0:
#             neg+=1
#         else:
#             zero+=1

#     return pos,neg,zero

# cnt_pos,cnt_neg,cnt_zero= pos_neg_zero(10,11,-2,-5,0,21,-15,0)
# print(cnt_pos)
# print(cnt_neg)
# print(cnt_zero)

#* Write a function that accepts any number of numeric arguments and returns the mode (most frequently 
#* occurring value). If multiple modes exist, return any one of them.

# def most_freq(*args):
#     dict={}
#     for i in args:
#         if i in dict:
#             dict[i]+=1
#         else:
#             dict[i]=1

#     freq=0
#     val=0
#     for i, key in dict.items():
#         if key>freq:
#             val=i
#             freq=key

#     return val

# result=most_freq(10,10,10,10,2,2,10,3,9,10,9,2,2)
# print(result)

#* Write a function analyze_numbers() that accepts a list of numbers and displays:
#* 1. Maximum value
#* 2. Minimum value
#* 3. Sum of all values
#* 4. Average value
#* Use Python built-in functions.

# def anlyze_numbers(nums):
#     maximum=max(nums)
#     minimum=min(nums)
#     Sum=sum(nums)
#     average=sum(nums)//len(nums)

#     return maximum, minimum, Sum, average

# numbers=[10, 20, 30, 40]
# Maximum, Minimum, Sum_of_all_values, Average= anlyze_numbers(numbers)
# print(f"Maximum: {Maximum}")
# print(f"Minimum: {Minimum}")
# print(f"Sum_of_all_values: {Sum_of_all_values}")
# print(f"Average: {Average}")

#* Create a lambda function to calculate the square of a number.
#* Accept a number from the user and display its square.

# square=lambda a:a**2

# num=int(input("enter number: "))
# print(square(num))

#* Write a program that:
#* • Generates a random number between 1 and 100.
#* • Finds its square root using the math module.

# import random
# import math

# num=random.randint(1,100)
# print(num)
# print(f"{math.sqrt(num):.2f}")

#* calculate_salary(basic_salary, bonus=2000)
#* The function should calculate and display:
#* Total Salary = Basic Salary + Bonus
#* Demonstrate the use of:
#* • Positional Arguments
#* • Keyword Arguments
#* • Default Arguments

# def calculate_salary(basic_salary, bonus=2000):
#     total_sal=basic_salary+bonus
#     return total_sal

# print("positional argument total salary: ",calculate_salary(29000,3000))
# print("keyword argument total salary: ",calculate_salary(bonus=3000, basic_salary=29000))
# print("positional argument total salary: ",calculate_salary(29000))

#* numbers = [1,2,3,4,5,6,7,8,9,10]
#* Perform the following operations:
#* 1. Use map() to generate squares of all numbers.
#* 2. Use filter() to extract even numbers.
#* 3. Use reduce() to calculate the sum of all numbers.

# from functools import reduce
# numbers = [1,2,3,4,5,6,7,8,9,10]

# square=map(lambda a:a**2, numbers)
# print(list(square))

# even_no=filter(lambda a:a%2==0,numbers)
# print(list(even_no))

# Sum=reduce(lambda a,b: a+b, numbers)
# print(Sum)

#* Create a decorator named execution_time() that:
#* Displays a message before function execution.
#* Executes the function.
#* Displays a message after function execution.
#* Apply this decorator to a function that calculates the factorial of a number.


# def execution_time(func):
#     def wrapper(a):
#         print("before function execution")
#         result=func(a)
#         print(result)
#         print("after function excution")

#         # return result
#     return wrapper

# @execution_time
# def factorial(num):
#     fact=1
#     for i in range(1,num+1):
#         fact=fact*i
#     return fact
# # print(factorial(5))
# factorial(5)

#* Create a generator function that generates dates for the next 7 days starting from
#* today's date.
#* Use the datetime module.

# import datetime

# # print(datetime.date.today())
# def next_7_days():
#     today=datetime.date.today()
#     for i in range (7):
#         yield today+datetime.timedelta(days=i)

# for date in next_7_days():
#     print(date)

#* Create a generator function named generate_numbers() that generates numbers from 1 to 10.
#* Display all numbers using a for loop.

# def generate_numbers():
#     for i in  range(1,11):
#         yield i

# for no in generate_numbers():
#     print(no, end=" ")

#* Create a generator function named even_numbers() that generates even numbers between 1 and 20.
#* Display the generated numbers.

# def even_numbers():
#     for i in range(1,21):
#         if i%2==0:
#             yield i

# for i in even_numbers():
#     print(i, end=" ")

#* Create a generator function named square_generator() that generates squares of numbers from 1 to 10.

def square_generator():
    for i in range (1,101):
        yield i**2

for i in square_generator():
    print(i, end=" ")