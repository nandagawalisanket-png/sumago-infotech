my_tuple = (1, 2, 3, 4)
my_list = list(my_tuple)
print(my_list)

l1=[1,2,3]
ti=list(l1)
print(ti)

t3=tuple(range(5,51,5))
print(t3)

t1=(1,2,3)
t2=(4,5,6)
t3=t1+t2 #concatination of tuple
print(t3)
t1*5 #multiplication of tule

t=(10,20,30,40,50,90,70,10,10)
print(t. count(10))
print(max(t))
print(min(t))
print(t.index(40))
t3=sorted(t)
sorted(t, reverse= True)

a=10
b=20
c=30
d=40
t=a,b,c,d  #tuple packing
print(t)

#t=(10,20,30,40,50)
#a, b, c, d = t # tuple unpacking
#print("a=", a, "b=", b, "c=", c, "d=", d)

marks=(20,30,40,50)
new_marks=[]
for x in marks:
    new_marks.append(x+2)
    print(new_marks)
  

#t1=input("enter your  first favourite movie name:")
#t2=input("enter your  second favourite movie name:")
#t3=input("enter your third favorite movie name:")
#movie (t1,t2,t3)
#print(movie)

s1={}
s1
print(type(s1))
s1={"shruti",12.5, True,0, False} # set unorderd
print(s1)

list1=[1,2,3,4]
t1=(10,20,30,40)
set1={10,20,30,40}
print(set1)
print(t1)
print(list1)








