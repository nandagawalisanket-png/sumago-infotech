#1
""" try:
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
   print("always excetute:") """


#""" 2
""" try:
   a=int(input("enter the value:"))
   print (a)
except ValueError:
   print("please enter integer number")  """


#3
""" try:
    list=[10,20,30,40,50.60]
    print(list[7])
except IndexError:
    print("value not present in list:")     """


#5
""" try:
    dic={"id":'1',"name":'shruti'}
    print(dic[city])
except KeyError:
 print("particular kley is not present in dictonary") """


#6
""" try:
    a=10
    b="sumago"
    c=a+b
except TypeError:
  print("do not add int and string")  """

#7
""" import math
try:
    a=int(input("enter the number:"))
    print("square root=",math.sqrt(a))
except ValueError:
    print("invalid input:") 
except:
    print("square roor are not found")        """


#8
""" try:
    a=int(input("enter the number"))
    print(a)
except ValueError:
    print("this cionversion is not possible:")    """


#9
""" try:
    a=(1,2,3,4,5)
    print(a[6])
except IndexError:
    print("particular index is not present")     """


#11
""" try:
    a=[10,20,30,40]
    c=max(a)
    print(c)
except TypeError:
    print("no one large number:") """


#12
""" try:
    list=[12,34,56,89]
    print(list.remove(6))
except ValueError:
    print("particular index is not present")     """


#13
""" try:
    a=int(input("enter the number:"))
    b=int(input("enter the number:"))
    print("addtion=",a+b)
    print("subtraction=",a-b)
    print("multiplication=",a*b)
    print("division",a/b)
except TypeError:
    print("error is handle here:")

except ZeroDivisionError:
    print("cannot divide by zero:")     """



#14
""" try:
    sum=0
    for i in range(5):
        n=int(input("enter the number:"))
        sum=sum+n
        print("sum=",sum)
except ValueError:
    print("please enter integer value ")        """


 #15
""" try:
    a=(input("enter the string:"))
    c=a[::-1]
    print(c)
except AttributeError:
    print("enter string value only")     """


#16
try:
   a=int(input("enter the length:"))
   b=int(input("enter the breadth:"))
   area=a*b
   print("area of reactangle:")
except ValueError:
   print("")   
