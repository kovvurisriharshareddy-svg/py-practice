# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 14:53:29 2026

@author: sri4s
"""

#### INPUT FORMATING
## 1.  create a profile

name = str(input("enter full name : "))
age = int(input("enter age : "))
gender = input("enter male or female or other : ")
collage = str(input("enter university name: "))
course = input("enter name of the course ")

print(f"I am {name} , {age} years old. I had completed {course} in {collage}")

## 2. ARTHEMATIC OPERATIONS

num1 = int(input("Enter 1st number: "))
num2 = int(input("Enter 2nd number: "))
#addition
print(num3 = num1+num2)
#substraction
print(num4 = num1-num2)
#division
print(num5 = num1/num2)

# floor division
print(num6 = num1//num2)
#modullus division
print(num7 = num1%num2)

#exponential
print(num8 = num1**num2)


## 3. accept 5 numbers from the user in asingle line

numbers = list(eval( input("Enter five numbers: ")))

# Display original list
print("Original List:", numbers)

# First and last elements
print("First Element:", numbers[0])
print("Last Element:", numbers[-1])

# Sum of elements
print("Sum:", sum(numbers))

# Maximum and minimum
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))

# Average
average = sum(numbers) / len(numbers)
print("Average:", average)


















