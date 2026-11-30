#* Q1. Student Class

# class Student:
#     def __init__(self,rno,nm,marks):
#         self.roll_no=rno
#         self.name=nm
#         self.marks=marks

#     def display(self):
#         print("Student details")
#         print(f"Roll no:{self.roll_no}")
#         print(f"Name:{self.name}")
#         print(f"Marks:{self.marks}")

# s1=Student(101,"Rochana",100)
# s1.display()

#* Q2. Employee Class
# class Employee:
#     def __init__(self,nm,emp_id,salary):
#         self.name=nm
#         self.eid=emp_id
#         self.sal=salary

#     def display(self):
#         print("Employee details")
#         print(f"Name:{self.name}")
#         print(f"Empoyee id:{self.eid}")
#         print(f"Salary:{self.sal}")

# e1=Employee("Rina",101,3000)
# e2=Employee("Tom",102,36500)

# e1.display()
# e2.display()

#* Q3. Accessing Class Members Outside the Class
# class BankAccount:
#     def __init__(self,ano,bal):
#         self.account_no=ano
#         self.balance=bal

#     def display(self):
#         print(f"account number: {self.account_no}")
#         print(f"balance: {self.balance}")

# b1=BankAccount(1001,345000)
# print(b1.account_no)
# print(b1.balance)

# b1.display()

#* Q4. Setter and Getter Methods

# class Person:
#     def __init__(self):
#         self.__age=0

#     def set_age(self,age):
#         if age<0:
#             print("age must be greater than zero")
#         else:
#             self.__age=age

#     def get_age(self):
#         return self.__age

# p1=Person()
# p1.set_age(21)
# print("age: ",p1.get_age())

#* Q5. Constructor and Destructor

# class Book:
#     def __init__(self,book_name,author):
#         self.bname=book_name
#         self.author=author

#     def display(self):
#         print("book name: ",self.bname)
#         print("author: ",self.author)

#     def __del__(self):
#         print("object deleted")

# b1=Book("harry potter", "jk rollin")
# b1.display()
# del b1

#* Q6. Inheritance and Superclass

# class Person:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age

# class Student(Person):
#     def __init__(self, name, age,rno,course):
#         super().__init__(name, age)
#         self.rno=rno
#         self.course=course

#     def display(self):
#         print(self.name)
#         print(self.age)
#         print(self.rno)
#         print(self.course)

# s1=Student("tom",21,101,"mca")
# s1.display()

#! Q7. Operator Overloading

# class Distance:
#     def __init__(self,val):
#         self.val=val

#     def __add__(self,other):
#         return self.val+other.val

# d1=Distance(30)
# d2=Distance(40)
# print(d1+d2)



# class Product:
#     def __init__(self,product_name,price):
#         self.pname=product_name
#         self.price=price

#     def __add__(self, other):
#         return self.price + other.price

# p1=Product("book",100)
# p2=Product("pen",50)
# print(p1+p2)


# class Student:
#     def __init__(self,student_name,marks):
#         self.sname=student_name
#         self.marks=marks

#     def __gt__(self, other):
#         return self.marks>other.marks

# s1=Student("Ram",78)
# s2=Student("Baloo",88)

# if s1>s2:
#     print(f"{s1.sname} has higher marks")
# else:
#     print(f"{s2.sname} has higher marks")




#! Q8. Static and Class Methods

# class Employee:
#     company_name="Mahindra"

#     def __init__(self,emp_name):
#         self.ename=emp_name

#     @staticmethod
#     def check_sal(sal):
#         if sal<20000:
#             print("salary nust be greater than 20000")
#         else:
#             print("salary is graeter than 20000")

#     @classmethod
#     def change_name(cls,new_name):
#         cls.company_name=new_name

#     def display(self):
#         print(self.ename)
#         print(Employee.company_name)

# e1=Employee("tom")
# e1.display()

# Employee.check_sal(25000)

# Employee.change_name("tcs")

# e1.display()




# class Company:
#     company_name="tech solutions"

#     def __init__(self,employee_id,employee_name,salary):
#         self.eid=employee_id
#         self.ename=employee_name
#         self.sal=salary

#     def display_details(self):
#         print(f"comapany name: ",self.company_name)
#         print(f"employee_id: ",self.eid)
#         print(f"employee_name: ",self.ename)
#         print(f"salary: ",self.sal)

#     @classmethod
#     def change_comapany(cls,newname):
#         cls.company_name=newname

#     @staticmethod
#     def is_valid_salary(sal):
#         if sal>0:
#             return True
#         else:
#            return False

# c1=Company(101,"tom",2000)
# c2=Company(102,"raj",2500)

# Company.change_comapany("tech mahindra")
# c1.display_details()
# c2.display_details()

# print(Company.is_valid_salary(2000))



#! Q9. Non-local Statement

# def outer_function():
#     count=0
#     def inner_function():
#         # nonlocal count
#         count=20
#         print("count: ",count)
#     inner_function()
#     # inner_function()

# outer_function()

# * Q10. Lambda Function
# largest=lambda a,b,c : max(a,b,c)

# print(largest(10,20,34))

# * Q11. Types of Argument Passing

# def student_details(name,course,city="pune"):
#     nm=name 
#     cour=course
#     cty=city

#     print(nm, cour,cty)

# student_details("tina","mca","mumbai")
# student_details(course="mba",city="goa",name="raj")
# student_details("sheena","mcom")

# *Q12. Variable-Length Arguments

# def calculate_total(*args):
#     print(f"sum= ",sum(args))
#     print(f"average= ",sum(args)/len(args))

# calculate_total(10,20,30,40,50)

# * Q13. Lambda with Filter

# numbers=[]
# for i in range(1,31):
#     numbers.append(i)

# filtered_list=list(filter(lambda a:a%3==0 and a%5==0,numbers))
# print(filtered_list)

#! Q14. Decorator Implementation

# def welcome_decorator(func):
#     def wrapper(name):
#         print("Welcome to Python Programming")
#         result=func(name)
#         print("Thank you")
#         return result
#     return wrapper

# @welcome_decorator
# def student_details(name):
#     return "student name: "+name

# result=student_details("tom")
# print(result)

# * Q16. Generator Function

# def numbers():
#     for i in range(10):
#         yield i

# for i in numbers():
#     print(i, end=" ")

#! container class delegation composition

# class Book:
#     def __init__(self,book_name,author,price):
#         self.bname=book_name
#         self.author=author
#         self.price=price

#     def display(self):
#         print(self.bname)
#         print(self.author)
#         print(self.price)

# class Library:
    
#     def __init__(self):
#         self.books=[]

#     def add_book(self,book_name,author,price):
#         b=Book(book_name,author,price)
#         self.books.append(b)

#     def display(self):
#         for book in self.books:
#             book.display()

# b1=Book("python programming","john",500)
# b2=Book("java programming","james",600)

# l1=Library()
# l1.add_book(b1)
# l1.add_book(b2)
# l1.display()

# class Patient:
#     def __init__(self,patient_id,patient_name,disease):
#         self.pid=patient_id
#         self.pname=patient_name
#         self.disease=disease

#     def display(self):
#         print(self.pid)
#         print(self.pname)
#         print(self.disease)

# class Hospital:
#     def __init__(self):
#         self.patients=[]

#     def add_patients(self,patient_id,patient_name,disease):
#         p=Patient(patient_id,patient_name,disease)
#         self.patients.append(p)

#     def display_patients(self):
#         for patient in self.patients:
#             patient.display()

# h1=Hospital()
# h1.add_patients(101,"tom","high fever")
# h1.add_patients(102,"riya","broken bone")
# h1.add_patients(101,"tina","chicken pox")
# h1.display_patients()


# ! Simple Inheritance
# class Vehicle:
#     def __init__(self,brand,model,year):
#         self.brand=brand
#         self.model=model
#         self.year=year

#     def display_vehicle(self):
#         print(f"brand: ",self.brand)
#         print(f"model: ",self.model)
#         print(f"year: ",self.year)

# class Car(Vehicle):
#     def __init__(self, brand, model, year,fueltype):
#         super().__init__(brand, model, year)
#         self.fueltype=fueltype

#     def display(self):
#         super().display_vehicle()
#         print("Fuel Type: ",self.fueltype)

# c1=Car("Toyota", "Innova", 2024, "Diesel")
# c1.display()

#! Multiple Inheritance

# class Academic:
#     def __init__(self,maths_marks,science_marks):
#         self.maths_marks=maths_marks
#         self.science_marks=science_marks

#     def display_academics(self):
#         print("maths_marks: ",self.maths_marks)
#         print("science_marks: ",self.science_marks)

# class Sports:
#     def __init__(self,sports_marks):
#         self.sports_marks=sports_marks

#     def display_sports(self):
#         print("sports_marks: ",self.sports_marks)

# class Student(Academic,Sports):
#     def __init__(self, maths_marks, science_marks,sports_marks,student_name):
# ?        Academic.__init__(self,maths_marks, science_marks)
# ?        Sports.__init__(self,sports_marks)
#         self.student_name=student_name

#     def calculate_total(self):
#         print(self.maths_marks+ self.science_marks+self.sports_marks)

#     def display_student_details(self):
#         print("Student Name:", self.student_name)
#         super().display_academics()
#         super().display_sports()
#         self.calculate_total()


# s1 = Student(80, 75, 90, "Rahul")
# s1.display_student_details()

# ! Multilevel Inheritance

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Employee(Person):
    def __init__(self, name, age,employee_id,salary):
        super().__init__(name, age)
        self.employee_id=employee_id
        self.salary=salary

class Manager(Employee):
    def __init__(self, name, age, employee_id, salary,department,bonus):
        super().__init__(name, age, employee_id, salary)
        self.department=department
        self.bonus=bonus

    def display_details(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Employee ID:", self.employee_id)
        print("Salary:", self.salary)
        print("Department:", self.department)
        print("Bonus:", self.bonus)
        print("Total Salary: ",self.salary+self.bonus)

m1=Manager("Priya",28,101,50000,"IT",10000)
m1.display_details()