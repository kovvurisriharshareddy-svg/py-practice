# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 14:18:21 2026

@author: sri4s
"""

##### DAY1 - INTRODUCTION

# 1.DISPLAY NAME, AGE, QUALIFICATION,CITY

print("My name is Sri Harsha Kovvuri")
print("I am 28 years old")
print("I have completed my pg in Mechatronics Systems")
print(" I graduated from Kingston University")
print("I live in Hyderabad")

## 2. TOTAL AND AVG MARKS OF A STUDENT IN 5 SUBJECTS

name = input("Enter student name : ")
sub1 = float(input("marks for sub1 : "))
sub2 = float(input("marks for sub2 : "))
sub3 = float(input("marks of sub3 : "))
sub4 = float(input("marks of sub4 : "))
sub5 = float(input("marks of sub5 :"))

total_marks = sub1 + sub2 + sub3 + sub4 + sub5 ## total marks of a student
avg_marks =  total_marks/sub5
print("Total marks :", total_marks)
print("Average marks : ", avg_marks)


## 3. CREATE A PROFILE GENERATOR USING PYTHON PROGRAMMING

name = input()
age = int(input("age :"))
branch =  input("enter branch :")
uni = input("enter University name :")
city= input("enter city name : ")

print("my name is {name}. i am {age} years old.i completed {branch} in {uni}. i live in {city}")

##4.SHOPPING BILL FOR  5 PRODUCTS WITH NAME QUANTITY AND PRICE
# 1st product
name_1= input("product name :")
quant_1= int(input("enter quantity :"))
price_1= float(input("enter price :"))

cost1 = quant_1*price_1

# 2nd product
name_2 = input("product name :")
quant_2 = int(input("enter quantity :"))
price_2 = float(input("enter price :"))

cost2 = quant_2*price_2

# 3rd product
name_3 = input("product name :")
quant_3 = int(input("enter quantity :"))
price_3 = float(input("enter price :"))

cost3 = quant_3*price_3

#4thprodut
name_4 = input("product name :")
quant_4 = int(input("enter quantity :"))
price_4 = float(input("enter price :"))

cost4 = quant_4*price_4

##sth product
name_5 = input("product name :")
quant_5 = int(input("enter quantity :"))
price_5 = float(input("enter price :"))

cost5 = quant_5*price_5


total_bill = cost1+cost2+cost3+cost4+cost5

print(name_1, quant_1, price_1, cost1)
print(name_2, quant_2, price_2, cost2)
print(name_3, quant_3, price_3, cost3)
print(name_4, quant_4, price_4, cost4)
print(name_5, quant_5, price_5, cost5)

print(" total :---------------", total_bill)


print("----------BILL---------")

##5. EMPLYEE SALARY CALCULATOR
emp_id = int("enter ID :")
emp_name= int("enter name : " )
emp_dep = int("enter Department Name : ")
emp_salary_basic = float("enter salary")

HRA = emp_salary_basic*0.2
DA = emp_salary_basic * 0.1

total_salary = emp_salary_basic +HRA + DA

print("Total salary of a employee is ", total_salary)




























