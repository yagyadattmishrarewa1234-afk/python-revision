marks=int(input("enter marks :"))
if marks>=33:
    print("pass")
else:
    print("fail")
    
age=int(input("Enter your age :"))
if age>=18:
    print("Eligible for vote")
else:
    print("Not eligible for vote")
    
age=int(input("Enter your age :"))
if age>18 and age<60:
    print("Eligible for loan")
else:
    print("Not Eligible")
    
email=input("Enter Your Email:")
if '@' in email:
    print("valid")
else:
    print("invalid")
    
char=input("enter :")   #.LOWER()
if char in "aeiouAEIOU":
    print("vovels")
else:
    print("con..")