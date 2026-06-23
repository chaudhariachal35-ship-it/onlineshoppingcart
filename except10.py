try:
   l=[10,20,30,40,50]
   print(l)
   index=int(input("enter the no to remove"))
   l.remove(index)
   print(l)
except ValueError:
   print("invalid value")   