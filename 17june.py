""" #default argument
def student(name,age=17):
    print(f"name is {name}")
    print(f"age is {age}")
#studenr('aman')
#student('heena',20)
student(age=15,name='raj')
 """
#variable length 
""" def number(*args):
    print(args)
number(1, 2, 3) """

""" def number(*args):
    for i in args:
        print(i)
number(1,2,3,4,5,6,7,8,9,10)
number('apple','bnana','orange') """

""" def information(name,*args):
    print("name is",name)
    for i in args:
        print(i)
information("arnav",45,56,67,78,90)        """

""" def addition (*args):
    total=0
    for n in args:
        total+=n
    print("tptal is",total) #sum of number
addition(1,2,3,4,5,6,7,8,9,10)       

 """

#keyword variable length
""" def student(name,**kwargs):
    print("name is",name)
    for k,v in kwargs.items():
        print(f"{k}==>{v}")


student(name='john',sub1=67,sub2=89,sub3=98,sub4=87)

 """

""" #lambda funtion
add =lambda a,b:a+b
print(add(20,80)) """


""" max_no=lambda a,b:a if a>b else b
print(max_no(50,70)) """


""" a=int(input("enter the number"))
check=lambda x:"even" if x%2==0 else"odd" 
print(check(a)) """

""" #filter ()function
l=[1,2,3,4,5,6,7,8,9,10]
even=lambda x: x%2==0
even_list=list(filter(even,l))
print(even_list) """

#map
""" l=[1,2,3,4,5,6,7,8,9,10]
sqr=lambda a:a**2
sqr_list=list(map(sqr,l))
print(sqr_list) """

#reduce
""" l=[1,2,3,4,5,6,7,8,9,10]
from functools import reduce
add=lambda a,b:a+b
total=reduce(add,l)
print(total) """
