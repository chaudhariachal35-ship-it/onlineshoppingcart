#exception handling 

try:
    a=10
    b="sumago"
    c=a+b
except TypeError:
    print(" do not add int and string")

try:
    print("value of z is ",z)

except NameError:
    print("variable not defiened")    

try:
    a=60
    b=20
    c=a/b
except ZeroDivisionError:
    print("do not divided by zero")

else:
    print("variable is zero")


try:
    a=int(input("enter first num:"))
    b=int(input("enter second  num:"))
    c=a/b
except ZeroDivisionError:
    print("do not divided by zero")

except ValueError:
    print("do not enter symbol,charactor")

else:
    print("division is ",c)
finally:
    print("always executed")

#index error
try:
    l=[1,2,3,4]
    print(l[5])
except IndexError:
    print("5 in index is not available")       

#key error
try:
    dict={"name":"achal","surname":"chaudhari"}
    print(dict['age'])
except KeyError:
    print("key is not defined")
