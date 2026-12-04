# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 15:33:00 2026

@author: sri4s
"""

## CHECK IF Y IS POWER OF X   (X**i == Y)

def expcheck(x,y):
    if x ==1:
        return y ==1
    
    pow = x
    while pow < y:
        pow *=x
    
    return pow == y

expcheck(2, 20)
expcheck(2,16)

#### check gcd or hcf of two numbers
#  a,b if 

def hcf(a,b):
    if (a==0 or b==0):
        return max(a,b) ### 0 cant be a factor so max(a,b)     
    
    result= min(a,b)
    while result>0:
        if (a%result==0 and b%result ==0):
            
            break
        result -=1

    return result            
hcf(11,5) 

#### 2nd solution

def hcf1(a,b):
    if a==1:
        return a
    if b == 1 :
        return b
    if a==b:
        return a
    
    if a > b:
        return hcf1(a-b,b)
    return hcf1(a,b-a)

hcf1(11,5)



def lcm(a,b):
    ## lcm * hcf = a*b
    return a*b/hcf1(a,b)

lcm(11,5)




def lcm1(a,b):
    # find largest number
    l = max(a,b)
    
    #find smallest number
    s = min(a,b)
    
    for i in range(l, l*s+1, l):
        if i%s ==0:
            return i






































