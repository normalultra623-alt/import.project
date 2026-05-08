# my_string = "programiz is Lit"

# print(my_string[0].upper() + my_string[1:12])


# a=int(input("1-ci eded daxil et: "))
# b=int(input("2-ci eded daxil et: "))

# print(a/b)
# print(a//b)
# print(a-b)
# print(a+b)
# print(a**b)

# print(a<b)

# a=int(input("eded daxil edin "))

# if a%2==0:
#     print("Bu eded cut ededdir")
# else:
#     print("tek ededdir")




# for i in range(1,51):
#     if i%2==0:
#         print(i)    
    

# a=int(input("eded daxil et : "))
# ters=0

# while a>0:
#     ters=ters*10+(a%10)
#     a//=10

# print(ters)


# nums=[3,7,2,9,1]

# print(max(nums))





# user='john Manners'

# user_str=user.capitalize()
# print(user_str)


# user=input("adiniz daxil edin ").capitalize()
# print(user)





# fee=4535
# discount_percent=10
# discount_amount=(discount_percent/100)*fee
# discounted_fee=fee-discount_amount
# print("Fee after discount", discounted_fee)

# age=22
# gpa=3.7
# result= age>=20 or gpa<=3.8
# print(result)

# from types import EllipsisType


# score=int(input("Enter your score: "))

# if score>=50:
#     print("You have passed your exams")
#     print("Congrations")

# elif score<50:
#     print("Sorry,you have failed your exam")

# if score>100 or score<0:
#     print("Score is invalid")
# elif score>=50:
#     print("You have passed your exams")
#     print("Congrations")
# else:
#     print("Sorry,you have failed your exam")

# from itertools import product


# number=int(input("Reqem daxil et: "))

# count=1

# while count<=10:
#     product=number*count
#     print(number,"x",count,"=",product)
#     count=count+1


# text=["P","y","t","h","o","n"]

# for character in text:
#     print(character)


# from itertools import product


# number=int(input("Enter an integer: "))

# for count in range(1,11):
#     product=number*count
#     print(number,'x',count,'=',product)
#     break

# from nt import replace


# message="How are you?"

# def greet():
#     global message
#     message="How are you?"
#     print("Message inside function",message)

# greet()
# print("Message outside function",message)


# languages=["Python","JavaScript","C++","Kotlin"]

# languages[1:3]=["Ruby","Dart"]
# print(languages)


# import timeitcls
# from math import sqrt

# def example():
#     a=[sqrt(x) for x in range(100)]

# print(timeit.timeit(example,number=10000))

# import time
# import timeit
# import random

# def fun():
#     return random.randint(100,800)

# t1=timeit.default_timer()
# fun()
# t2=timeit.default_timer()

# print(t2+t1)


# import sys

# for line in sys.stdin:
#     if 'q'==line.rstrip():
#         break
#     print(f'input:{line}')
# print("Exit")

# import sys
# sys.stdout.write('Geeks')

# import sys
# def fun(*args):
#     print(*args, file=sys.stderr)

# fun("Hello World")

# import sys
# n=len(sys.argv)

# print("Total arguments passed:",n)
# print("Name of Python script:",sys.argv[0])
# print("arguments passed:",end=" ")

# for i in range(1,n):
#     print(sys.argv[i],end=" ")

# Sum=0
# for i in range(1,n):
#     Sum+=int(sys.argv[i])

# print(Sum)


# import sys 
# age=17
# if age<18:
#     sys.exit("Age less than 18")
# else:
#     print("Age is not less than 18")


# import sys
# print(sys.path)

# import sys
# sys.path=[]
# import pandas

# import sys
# print(sys.modules)


# import sys
# a='Geeks'
# print(sys.getrefcount(a))




# import random 
# import timeit

# number=[random.uniform(1,10000) for _ in range(1000)]

# def max_sort(lst):
#     temp=lst.copy()
#     temp.sort()
#     return temp[-1]

# def max_algorithm(lst):
#     maximum=float('-inf')

#     for num in lst:
#         if num>maximum:
#             maximum=num

#     return maximum

# time1=timeit.timeit(lambda:max_sort(numbers),number=1000)
# time2=timeit.timeit(lambda:max_algorithm(numbers),number=1000)

# print("Sort üsulu:",time1)
# print("Alqoritm üsulu",time2)


# import time

# start=time.time()

# text = 'I live in New York'
# textreverse = text[::-1]
# vowels = 'aeiuo'
# result = ''

# for char in textreverse:
#     if char not in vowels:
#         result += char
# print(result)

# end=time.time()

# print("İşləmə müddət:",end-start,"saniye")


# import time

# start=time.time()

# text = list('I live in New York')
# text.reverse()
# vowels = 'aeiuo'



# for char in text:
#     if char not in text:
#             text.remove(char)

# print(''.join(text))

# end=time.time()

# print("İşləmə müddəti:", end - start, "saniyə")



# for value in range(1,6):
#     print(value,"iteration")





# class Student:
#     def check_pass_failed(self):
#         if self.score>=40:
#             return True
#         else:
#             return False

# student1=Student()
# student1.name="Harry"
# student1.score=85

# did_pass=student1.check_pass_failed()
# print(did_pass)

# student2=Student()
# student2.name="Paul"
# student2.score=38

# did_pass=student2.check_pass_failed()
# print(did_pass)



# class Student:
#     def check_pass_fail(self):
#         if self.marks>=40:
#             return True
#         else:
#             return False

#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks


# student1=Student("Harry",85)
# student2=Student("Janet",30)
# print(student1.name)
# print(student1.marks)
# print(student2.name)
# print(student2.marks)
# did_pass=student1.check_pass_fail()
# print(did_pass)
# did_pass=student2.check_pass_fail()
# print(did_pass)



# import numbers


# class Complex:
#     def __init__(self,real,imag):
#         self.real=real
#         self.imag=imag

#     def add(self,number): 
#         real=self.real+number.real
#         imag=self.imag+number.imag
#         result=Complex(real,imag)
#         return result

# n1=Complex(5,6)
# n2=Complex(-4,2)
# result=n1.add(n2)
# print("real= ",result.real)
# print("imag= ",result.imag)



import json

with open('path_to_file/person.json', 'r') as f:
  data = json.load(f)

print(data)