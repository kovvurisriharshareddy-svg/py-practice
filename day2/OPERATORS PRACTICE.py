# -*- coding: utf-8 -*-
"""
Created on Wed Dec  2 15:12:24 2026

@author: sri4s
"""

#### OPERATIONS IN PYTHON

#1. DO ARTHEMATIC OPERATIONS ON TWO NUMBERS
num1 = int(input("enter 1st number : "))
num2 = int(input("enter 2nd number : "))

print("Addition : ", num1+num2)
print("Substraction : ", num1-num2)
print("Multiplication : ", num1*num2)
print("Division : ", num1/num2)
print("Floor Division :", num1//num2)  # results in quotient
print("Exponentiation : ", num1**num2)

### 2. find if ist number is greater than the second

num3 = int(input("enter 1st number : "))
num4 = int(input("enter 2nd number : "))

print(" check num3 is greater than num4:", num3>num4)

###3.

a = 50
a+=a
print(a )
a*=a
print(a)
a-=a
print(a)
a/=a
print(a )
a//=a
print(a )
a%=a 
print(a)
a**=a
print(a)


#4.

age = int(input("Enter student age: "))
percentage = float(input("Enter student percentage: "))
income = float(input("Enter family annual income: "))

eligible = (age >= 18 and age <= 25) and (percentage >= 85) and (income < 300000)

print("Scholarship Eligibility:", eligible)

#### 5. searching for programming laguages

languages = [
    input("Enter language 1: "),
    input("Enter language 2: "),
    input("Enter language 3: "),
    input("Enter language 4: "),
    input("Enter language 5: ")
]

search = input("Enter language to search: ")

print("Available:", search in languages)
print("Not Available:", search not in languages)

### 6.

# Create two different lists with same elements

list1 = [10, 20, 30, 40]
list2 = [10, 20, 30, 40]

print("List 1:", list1)
print("List 2:", list2)

print("list1 == list2:", list1 == list2)# Equality comparison
print("list1 is list2:", list1 is list2) ## Identity comparison

print("ID of list1:", id(list1))
print("ID of list2:", id(list2))

# Assign list1 to another variable
list3 = list1

print("list1 == list3:", list1 == list3)
print("list1 is list3:", list1 is list3)

print("ID of list1:", id(list1))
print("ID of list3:", id(list3))














































