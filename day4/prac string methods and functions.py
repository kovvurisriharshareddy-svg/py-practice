# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 19:03:13 2026

@author: sri4s
"""

name = input("enter the name : ")
city = input("enter city name : ")
collage = input("enter university name : ")

print("length of string name : ", len(name))
print("length of string city : ", len(city))
print("length of string collage : ", len(collage))

### 2. STRING INDEXING AND STRING SLICING

string1 = input("Enter a string : ")

# display first charcter
print(string1[0])
# display last charcter
print(string1[-1])

#display first three charcters
print(string1[:3])
#display last three charcters
print(string1[-1:-4])

#display string in reverse
print(string1[: :-1])

##3.string operators
string1 = input(" enter string1 : ")
string2 = input("enter string2 : ")

# join both strings
print(string1+string2)

#display both strings with space b/w them
print(string1 + " " + string2)

# repeat first string 5 times
print(string1*5)

#first sring lower case second string lower case
print(string1.lower() + string2.upper())

#4. NAME FORMATTING APPLICATION
name1 = input(" enter ful name with unnecessary letters and diff case letters : ")

# strip spaces 
print(name1.strip())

# NAME IN UPPER CASE
print(name1.upper())
## NAME IN LOWER CASE
print(name1.lower())

#NAME INTITLE
print(name1.title())

# number of charcters in cleaned name
print(len(name1.strip()))

# splitng it first and second name
print(name1.split())


##5.
# write a sentence
sen = input("write a sentence : ")
# total no.of cahrcters
print(len(sen()))
# total number of words
print(len(sen.split()))
## total number of spaces
print(sen.count(" ") )
#totaol no of vowels 
total_vowels = sen.count("a") +sen.count("e")+sen.count("i")+sen.count("o")+sen.count("u")
print("total no .of vowels = ",total_vowels)
# total consonents
total_consonents = len(sen)-total_vowels- sen.count(" ")
print("total no.of consonents = ", total_consonents)
### if there are digits
# Initialize counters
vowels = 0
consonants = 0
digits = 0

# 4, 5 and 6. Count vowels, consonants and digits
for ch in sen:
    if ch in "aeiou":
        vowels += 1
    elif ch.isalpha():
        consonants += 1
    elif ch.isdigit():
        digits += 1

print("Total vowels:", vowels)
print("Total consonants:", consonants)
print("Total digits:", digits)



































