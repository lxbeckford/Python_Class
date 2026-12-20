# -*- coding: utf-8 -*-
"""
Created on Sun Oct 26 16:10:52 2025

@author: User
"""

## Sum of Squares

# total = 0
# for i in range(1,49):
#     total +=i**2
# print("Sum of squares which arush could not answer", total)
    
 #   1^2+2^2+3^2+.....48^2
 

# total = 0
# for i in [100,200]:
#     total += i**2
# print("Answer = ", total)
    

# total = 0
# for i in range (100,201,100):
#     total += i**2
# print(total)


# print(sum(i**2 for i in [100,200]))

# def table(n):
#     for i in range(1,11):
#         print(n,"x",i, "=",n*i)
        
# table(1)



# #factorial

# def factorial(n):
#     result= 1
#     for i in range(1,n+1):
#         result *=i#
#     return result

# print(factorial(99))


# pairs = [(x,x+100) for x in range(100,301,100)]
# for a,b in pairs:
#     result = a**2 + b**2
#     print(f"{a}2 +{b}2 = {result}")
    
# length_cm = 10
# width_cm = 5
# area_cm2 = length_cm*width_cm
# print(area_cm2)


# mood = "heads"
# if mood == "tails":
#     print("aarush wants to play")
    
# else:
#     print("text someone")
    
    
    
# mood = input("Type heads or tails")

# if mood == "":
#     print("oops you didnt flip yet")
# elif mood == "heads":
#     print("double the money!")
# elif mood == "tails":
#     print("Bank gets all the money")
# else:
#     print("that is cheating!Please play properly")
#     print("you can choose either heads or tails")
    
    
# import random 
# mood = random.choice(["Heads","Tails"])
# print("You fliped", mood)


import random 
for i in range(3):
    mood = random.choice(["Heads","Tails"])
    print(f"flip{i+1} shows {mood}")
    
    if mood =="heads":
        print("chill")
    else:
        print("learn python")
    print("_" * 30)