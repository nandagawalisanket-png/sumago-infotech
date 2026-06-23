""" #1
l=[10,15,22,23,40,55,60]
even=lambda x:x%2==0
even_list=list(filter(even,l))
print(even_list)
#2
l=[-10,5,-3,8,0,15,-7]
positive=lambda x:x<=0
positive_list=list(filter(positive,l))
print(positive_list)

#3
name=["Aman","Rahul","Anjali","Priya","Akash"]
a=(list(filter(lambda z: z.startswith("A"),name)))
print(a)

#4
list1=["cat","elephant","dog","tiger","hippotamus"]
a=list(filter(lambda z: len(z)>5,list1 ))
print(a)

#5
salary={"shruti":50000,"bharat":60000,"shreya":30000,"guddu":20000}
a=list(filter(lambda z: z[1]>40000 ,salary.items()))
print(a)

#map()
#6
l=[1,2,3,4,5]
sqr=lambda a:a**2
sqr_list=list(map(sqr,l))
print(sqr_list)
 """

#7
""" l=["Rahul","Aman","Priya","Neha"]
a=list(map(lambda z:z.upper(),l))
print(a)

#8
l1=[0,20,30,40]
a=list(map(lambda s:(s*9/5)+32,l1))
print(a) """

#9
""" l2=[100,200,300,400]
a=list(map(lambda s:(s*18/100+s),l2))
print(a)        """

#10
""" l3=[3000,40000,50000]
a=list(map(lambda z:z*10,l3))
print(a) """


#11
""" l=[10,20,30,40,50]
from functools import reduce
add=lambda a,b:a+b
total=reduce(add,l)
print(total) 
 """
