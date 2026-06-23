try:
   
   numbers =list(map(int,input("enter the list").split()))

   print("Largest number:", max(numbers))

except ValueError:
   print("invalid value")