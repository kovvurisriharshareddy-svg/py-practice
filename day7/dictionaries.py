# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 16:07:59 2026

@author: sri4s
"""

###dictionaries
#1.
student = {"id": "234", "name": "harsha", "age": 23,"collage":"GMR"}
print(student)
print(student["id"])
print(student["name"])
print(student["age"])
print(student["collage"])

print(student.keys())
print(student.values())
print(len(student.keys()))

#2.

# Create a dictionary
languages = {
    "Python": "Guido van Rossum", "Java": "James Gosling","C": "Dennis Ritchie",
    "C++": "Bjarne Stroustrup","JavaScript": "Brendan Eich"
}
print("Original dictionary:", languages)
print("Python creator:", languages["Python"])

languages["Ruby"] = "Yukihiro Matsumoto"

languages["Java"] = "James Gosling (Updated)"
languages.pop("C++")

if "Python" in languages:
    print("Python exists")
else:
    print("Python does not exist")
print("Final dictionary:", languages)


#3. Create a dictionary
products = {
    "Laptop": 55000,"Mobile": 2000,"Keyboard": 1500,"Mouse": 800,"Monitor": 12000}

print("Product names:")
for i in products.keys():
    print(i)
print("\nProduct prices:")
for i in products.values():
    print(i)

print("\nProduct details:")
for i, j in products.items():
    print(i, ":", j)

print("\nTotal products:", len(products))

copy_products = products.copy()

copy_products.clear()

print("\nOriginal dictionary:", products)
print("Copied dictionary:", copy_products)

#4

salaries = {"1":10000, "2":20000,"3":30000,"4":40000,"5":50000}

id = str(input())
if id in salaries.keys():
    print("emp_id : ", id)
else:
    print("not a employee")
salaries["1"]= 15000    
salaries.pop("2")
print(salaries)
total =0 
for i in salaries.keys():
    total = total+salaries[i]

print(max(salaries.values()))
print(min(salaries.values()))




































