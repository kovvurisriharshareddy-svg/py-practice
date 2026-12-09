# -*- coding: utf-8 -*-
"""
Created on Wed Dec  9 14:26:22 2026

@author: sri4s
"""

#### LISTS IN PYTHON

## 1. 


# Create a list of marks
marks = [85, 90, 78, 95, 82]

# Display complete marks list
print("Complete marks list:", marks)

# First subject mark
print("First subject mark:", marks[0])

# Last subject mark
print("Last subject mark:", marks[-1])

# Total marks
total = sum(marks)
print("Total marks:", total)

# Average marks
average = total / len(marks)
print("Average marks:", average)

# Highest marks
print("Highest marks:", max(marks))

# Lowest marks
print("Lowest marks:", min(marks))



##2.LIST INDEXING AND SLICING

# create a list containg 10 numbers

num = [1, 2, 3, 4, 5, 6, 7, 8, 9, 19]

# display first 5 elements
print(num[0:5])

# display last 5 numbers
print(num[-1:-6])
#display element from index 2 to index 6
print(num[2:7])
#display elements in revers order
print(num[: :-1])

#display elements at even index 
print(num[ : :2])

#display elements at odd index numbers
print(num[1: :2])


## LIST OPERATIONS

lang1 = ["c", "c+", "c++", "python", "java"]
lang2 = ["html", "sql", "nosql", "mongodb", "ruby"]

# list concatination
print(lang1+lang2)

#list repetation
print(lang1*3)

# check if python in list
print("python" in lang1)

#total number of elements in the list
print("total no.of elemrnts in lang1 : ",len(lang1))
print("total no.of elemets in lang2 : ", len(lang2))

# update one element in the list
lang1[2] = "swift"
print("updated lang1 list: ",lang1)

#display final lists
print(lang1)
print(lang2)
print(lang1+lang2)

## 4. SHOPPING CART MANAGEMENT

# Create an initial shopping cart
cart = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]

print("Initial shopping cart:", cart)

#  Add two new products
cart.append("Mobile")
cart.append("Charger")
print(cart)

#  Remove one product
cart.remove("Mouse")
print(cart)
#  Update an existing product
cart[1] = "Wireless Keyboard"
print(cart)

#  Insert a product at a specific position
cart.insert(2, "Smart Watch")
print(cart)

#  Display final shopping cart
print("Final shopping cart:", cart)

#  Display total number of products
print("Total number of products:", len(cart))

## sorting and filtering

# display the original list

list1 = [3, 7, 11, 9, 10, 23, 1, 17, 8, 12]
print(list1)

# sort in ascending order
list1.sort()
print(list1)

#sorting in descending order
list1.sort(reverse= True)
print(list1)

# find second largest number
print(list1[1])

#find second smallest number
print(list1[-2])

# Display even numbers
print("Even numbers:")
for i in list1:
    if i % 2 == 0:
        print(i)

# Display odd numbers
print("Odd numbers:")
for i in list1:
    if i % 2 != 0:
        print(i)















































































