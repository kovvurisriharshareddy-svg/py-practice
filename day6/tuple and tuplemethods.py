# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 16:23:47 2026

@author: sri4s
"""


# 1. Create a tuple containing student details
student = (1, "harshs", 22, "Data Science", "KBR collaege")

# Display complete tuple
print("Student Details:", student)

# Display each element using positive indexing
print("Student ID:", student[0])
print("Student Name:", student[1])
print("Student Age:", student[2])
print("Student Course:", student[3])
print("College Name:", student[4])
# Display elements using negative indexing
print("College Name:", student[-1])
print("Course:", student[-2])
print("Age:", student[-3])
print("Name:", student[-4])
print("Student ID:", student[-5])

# Total number of elements
print("Total number of elements:", len(student))

### 2. tuple containing 10 numbers
numbers = (1,2,3,4,5,6,7,8,9,10)
print(numbers[0])
print(numbers[-1])
print(numbers[0:5])
print(numbers[2:7])
print(numbers[::-1])
print(numbers[: :2])

## 3.
t1 =("python", "c", "c+","c++", "java")
t2 = ("java","html", "r", "swift", "sql")

print(t1+t2)
print(t1*3)
print("python" in t1)
print("python" in t2)
print("total no of elemnts : ", len(t1)+len(t2))
print(" find postion of c in t1 : ", t1.find("c"))
print("count nunber of times c appears in t1 : ", t1.count("c"))


## 4. create tuple for employee details and update it
employee = (101, "Ravi", "IT", "Python Developer", 35000)
print("Original Employee Details:", employee)
emp_id, emp_name, department, designation, salary = employee

print("\nEmployee Details:")
print("Employee ID:", emp_id)
print("Employee Name:", emp_name)
print("Department:", department)
print("Designation:", designation)
print("Salary:", salary)


new_salary = 45000

updated_employee = (emp_id, emp_name, department, designation, new_salary)
print("\nUpdated Employee Details:")
print("Employee ID:", updated_employee[0])
print("Employee Name:", updated_employee[1])
print("Department:", updated_employee[2])
print("Designation:", updated_employee[3])
print("Salary:", updated_employee[4])

#5 .
tup1 = tuple(map(int, input("enter 10 numbers: ").split(" ")))
tup1.sort()
print(tup1)
sort_tup1 = sorted(tup1)
sort_tup2 = sorted(tup1, reverse=True)
print("highest number : ", max(tup1))
print("least number: ", min(tup1))
# ascending order
print("ascending order: ", sort_tup1)
print("descending order : ", sort_tup1)
print(tup1.index(3))
total =  sum(tup1)
print("total : ", total)
avg = total/len(tup1)
print("averge :",avg)

print("second highest: ", sort_tup1[-2])


## 6.
tu1 = tuple(eval(input("enter numbers")))
print(tu1)
#uniaque
unique = set(tu1)
print("unique elements : ", unique)

dup = []
for i in range(len(tu1)):
    if tu1.count(i) >1:
        dup.append(i)
        
print("duplicate elements : ", dup)
        
 

































