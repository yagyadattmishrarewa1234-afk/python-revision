'''
# WAP to display the last digit of a number. (Don’t use indexing for this)

num=int(input("Enter your number:"))
if num<10:
   print(num)
else:
    last=num%10
    print(last)

    
    
#WAP to check if the 3rd last character of a string is a vowel or not.

word=input("Enter your word:").lower()
lista=list(word)
print(lista[-3])
if lista[-3] in "aeiou":
    print("vowel")
else:
    print("not vowel")
    
    
    
#Check if the first and last number of a list is same or not. Take a pre-defined list in the code itself.

list1=[10,20,30,20,10]
if list1[0]==list1[-1]:
    print("Same")
else:
    print("diffrent")    
    
    
    
#Write a Python program to check whether a string starts with vowel or not.

word=input("Enter your word:").lower()
lista=list(word)

if lista[0] in "aeiou":
    print("vowel")
else:
    print("not vowel")
    


#WAP to calculate percentage of a student through 5 subjects. Take marks as input from the user. Using percentage print which grade the student has scored.

s1=int(input("Enter s1 mark:"))
s2=int(input("Enter s2 mark:"))
s3=int(input("Enter s3 mark:"))
s4=int(input("Enter s4 mark:"))
s5=int(input("Enter s5 mark:"))

s=s1+s2+s3+s4+s5
per=s/5
print("percentage = ",per)

if per>=80:
    print("pass with A grade")
elif per>=60 and per>=79:
    print("Pass with B grade")
elif per>=33 and per<=59:
    print("Pass with c grade")
else:
    print("fail")

#write a program for login with otp

import random
import time 
mobile=int(input("Enter Your Mobile Number :"))
lista=list(str(mobile))
if (lista[0]=="6"or lista[0]=="7" or lista[0]=="8" or lista[0]=="9") and len(lista)==10 :  
    get_otp=random.randint(0000,9999)
    print(get_otp)
    otp=int(input("Enter otp: "))  
    print("Processing....")
    time.sleep(2)

    if otp==get_otp:
        print("login")
    else:
        print("invalid Detils")
        
else:
    print("Enter Valid Number")

'''   
#wap for atm using if else only.

balance=int(input("Enter Your balance :"))
print("\nChoose What you want: ")
print("1. Credit Amount\n2. Debit Amount\n3. Balance Check\n")
num=int(input("Enter a Number: "))
 
if num==1:
    print("You have choosen Credit Money option")
    credit=int(input("Enter Amount for Credit : "))
    new_balance=balance+credit
    print(f"Your Updated Balance Is ₹{new_balance}\n")
elif num==2:
    print("You have choosen Debit Money option")
    debit=int(input("Enter Amount for Withdrawal : "))
    new_balance=balance-debit
    print(f"Your Updated Balance Is ₹{new_balance}\n")
elif num==3:
    print(f"Current Balance Is ₹{balance}\n")
else:
    print("Enter Valid Option\n")
