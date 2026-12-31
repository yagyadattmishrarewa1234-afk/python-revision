# %% [markdown]
# # Python 

# %% [markdown]
# ***python is a high level language***

# %% [markdown]
# 1. Data Type 
# 2. Variable 
# 3. Function 
# 4. print() -> output
# 5. input() -> take an input from user (string)

# %%
a=10
print(a)

# %%
a=10
a=50
print(a)

# %%
a=10
print("a = ",a)

# %%
a=10
b="10"
c=1.50
d=True
print(a)
print(b)
print(c)
print(d)
print(type(a))
print(type(b))
print(type(c))
print(type(d))

# %%
a="10"
b="20"
print(a+b)

# %% [markdown]
# Type casting -> convert one data type into another data type 

# %%
a="10"
b="15"

sum=int(a)+int(b)
print(sum)

# %%
a=3.14
b=5
print(int(a)+b)

# %%
a=input("Enter number: ")
print(int(a)+5*2/3)


# %%
cp=int(input("Cost price ₹"))
sp=int(input("Selling Price ₹"))
profit = sp-cp
print("Profit: ₹",profit)

profit_margin  = (profit/sp)*100

print("Profit Margin ",round(profit_margin,2),"%")

# %%
p=10000
r=float(input("Rate (in %): "))
t=int(input("Duration (in month): "))

si=(p*r*(t/12))/(100)

print("Interest : ₹",si)



# %%
p=5000
r=9.5
t=2

Amount=p*(1+r/100)**t

print(Amount)

ci =Amount-p
print(ci)

# %% [markdown]
# # Operators ->
# 1. **Special Symbol is Called Operators**
# 1. Arithmetic Operator -> use for calculations 
# 2. Assignment Operator -> Assign a value of a variable 
# 3. Relational Operator -> compare two or more values 
# 4. Logical Operator -> combine two or more values 
# 5. membership Operator -> check value in ____________
# 6. Identity Operator -> match value and objects are same 

# %%
#1. Arithmetic Operator -> use for calculations
'''
+
-
*
/
%
//
**
'''

a=5
b=4

print(a+b)  #9
print(a-b)  #1
print(a*b)  #20
print(a/b)  #1.25
print(a%b)  #1
print(a//b) #1
print(a**b) #625

# %%
#2. Assignment Operator -> Assign a value of a variable 
a=5
# Assignment Operator ?
a=5
print(a)
a+=3
print(a)
a-=4
print(a)

# %%
#3. Relational Operator -> compare two or more values 
a=10
b=10
print(a>b)  #False
print(a<b)  #False
print(a>=b) #True
print(a<=b) #True
print(a==b) #True
print(a!=b) #False

# %%
#4. Logical Operator -> combine two or more conditions 
'''
and -> all(&) conditions are true 
or -> any(|) one condition is true 
not -> (~)true <-> false 
''' 
Status = True
print(Status)
print(not(Status))


# %%
a=True
b=False

print(a and b)
print(a or b)

# %%
print(True and True and True)
print(True or False or False)

# %%
#5. membership Operator -> check value in ____________
'''
in  -> True  (for i in range/ if not in found)
not in -> False 
'''
name = "python"
print('a' in name)
print('s' not in name )

# %%
email ="rajputakshatgmail.com"

print('@' in email)


# %%
email=input("Enter Email Id: ")

print('@' in email)


# %% [markdown]
# string -> group of characters 
# list -> group of string/numbers

# %%
result=["Amit","Sumit","Mohit","Rohit","Ramu"]

student=input("Enter Your name: ")

print(student in result)

# %%
#6. Identity Operator -> match value and objects are same 
'''

What is difference between == or is?
Ans: == compare two values/ is compare values and objects 
is 
is not 
'''

a=10
b=10
print(a is b)

# %%
a=[10,20,30]
b=[10,20,30]
c=a

print(a==b)
print(a is b)
print(a is c)

# %%
a=10
print(a)
print(type(a))

# %%
a=10.50
print(a)
print(type(a))

# %%
a="10"
print(a)
print(type(a))

# %%
a=[10,20,30]    #list
print(a)
print(type(a))

# %%
a=(10,_)  #Tuple
print(a)
print(type(a))

# %%
a={10,20,40,30} #set
print(a)
print(type(a))

# %%
a={"a":10}  #dict {Key:Value}
print(a)
print(type(a))

# %%
#List Data Type -> group of items(string/list/tuple/int/float/set)
#2 -> collection of different type of data 
#Array -> silimar type of data 
# List Indexing Start from 0 to n-1
#list created by [start:stop+1:step]
#mutable (allow change/update/delete)
#order 

# %%
a=[100,200,300,400,400]
print(a)
print(type(a))

# %%
#Access
#Indexing --> access single element  
#slicing  --> acces from range 
print(a[1])

# %%
print(a[3])

# %%
print(a[-1])

# %%
stu=[101,"Amit",95.50,"10th","vijay nagar"]
print(stu[1],stu[2])

# %%
print(stu[-1])

# %%
print(stu[0:3])

# %%
print(stu[1:3])

# %%
print(stu[:3])

# %%
print(stu[2:])

# %%
print(stu[::1])

# %%
print(stu[::2])

# %%
print(stu[::3])

# %%
print(stu[::-1])

# %%



