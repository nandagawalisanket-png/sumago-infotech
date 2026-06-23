#exception handling
#1(type error)
""" try:
    a=10
    b="sumago"
    c=a+b
except TypeError:
  print("do not add int and string")  

try:
  print("value of z is",z)

except NameError:
   print("variable is not defined") 




try:
   a=int(input("enter first num:"))
   b=int(input("enter second num:"))
   c=a/b
except ZeroDivisionError:
   print("do not divide by zero")

except ValueError:
   print("do not enter symbol,character:")

else:
   print("division is",c)
finally:
   print("always excetute:")             
      """


#index error
""" try:
    l=[1,3,4,5,6]
    print(l[6])

except IndexError:
    print("6 th indexbis not available in list:")



#key error
try:
    dict={"shruti":'34',"shreya":'45',"bharat":'23'}
    print(dict[4])
except KeyError:
    print("4 th key is not available in dictnory:")            

     """


