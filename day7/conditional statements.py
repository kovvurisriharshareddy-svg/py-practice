# -*- coding: utf-8 -*-
"""
Created on Fri Dec 18 16:42:23 2026

@author: sri4s
"""

####  conditional statements
#1
n = int(input())
if n>0:
    print("positive")
elif n ==0:
    print("Zero")
else:
    print("Negative")

#2.
n = int(input())
if n%2 == 0:
    print("number is even")
else:
    print("odd")

#3.
name = str(input("enter name: "))
age = int(input("age : "))
country= str(input("country : "))

if age >=18:
    print(name + " is qualified to vote")
else:
    print(name+ " is not qualified to vote")

#4
name = str(int(input()))
sub1 = int(input("enter marks : "))
sub2 = int(input("enter marks : "))
sub3 = int(input("enter marks : "))
sub4 = int(input("enter marks : "))
sub5 = int(input("enter marks : "))

## assumiung each subject max marks i s 100
max_marks = 500
total =  sub1+sub2+sub3+sub4+sub5

perc= (total/max_marks)*100
if perc >=90:
    print(f"{name} score is GRADE A")
elif 80>=perc<90:
    print(f"{name} score is GRADE b")
elif  70>= perc >80:
    print(f"{name} score is GRADE c")
elif 60 >= perc >70:
    print(f"{name} score is GRADE d")
elif 40 >= perc >60:
    print(f"{name} score is GRADE e")
else:
    print(f"{name} has failed")
    
#5
cust_name = str(input())
cust_id = str(input())
units = int(input("Enter number units consumed : "))

if units <=100:
    print(total = 2*units)
elif 100 >units <=200:
    print(total = (100*2)+ (units-100)*3)
elif 200 <units <= 300:
    print(total = (100*2)+(100*3)+(units -200)*5)
else:
    print(total= (100*2)+(100*3)+(100*5)+(units-300)*7)

#6
name = str(input("enter name : "))
salary = int(input("enter salary : "))
exp_years = int(input(" Enter years of experience : "))
rating  = int(input("enter rating  b/w 1 & 5 : "))

if exp_years >=5 and rating >3:
    print("BONUS IS 20%")
    total_salary = salary*1.2
    print("total salary is ",total_salary)
elif exp_years >=3 and rating >= 3:
    print("BONUS IS 10%")
    total_salary = salary*1.1
    print("total salary is ",total_salary)
else:
    print("BONUS IS 5%")
    total_salary = salary*1.05
    print("total salary is ",total_salary)

#7.
name = input("enter Account holder name: ")
balance = float(input("enter Account Balance : "))
w_amount = float(input("enter withdrawl amount : "))
pin = int(input("enter ATM pin : "))
## asume correct pin is 1234

if pin == 1234:
    if w_amount<=0:
        print("INVALID AMOUNT")
    elif w_amount>balance:
        print("INSUFFICIENT BALANCE")
    else:
        if w_amount%100 ==0:
            print("WITHDRWL PROCESSING")
        else:
            print("INVALIUD")
else:
    print("INVALID")
    
#8
name = input("enter customer name: ")
pr_name = input("enter product name :")
pr_price = float(input("enter product price :"))
mem_type = input("select one: regular, silver, gold").lower()
location = input("select one: local , non-local : ").lower()

if location == "local":
    if mem_type == "gold":
        print("discount is 10% and delivery price 50")
        total = pr_price*0.9+50
        print("total = ", total)
    elif mem_type == "silver":
        print("discount is 5% and delivery price 50")
        total = pr_price*0.95+50
        print("total = ", total)
    else :
        print("no discount and delivery price 50")
        total = pr_price+50
        print("total = ", total)
else:
    if mem_type == "gold":
        print("discount is 10% and delivery price 100")
        total = pr_price*0.9+100
        print("total = ", total)
    elif mem_type == "silver":
        print("discount is 5% and delivery price 100")
        total = pr_price*0.95+100
        print("total = ", total)
    else :
        print("no discount and delivery price 50")
        total = pr_price+100
        print("total = ", total)
 
#9






















































































