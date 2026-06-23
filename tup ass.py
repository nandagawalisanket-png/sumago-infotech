t=(10,20,30,40,50)
print

print("first element=",t[0])
print("last element=",t[4])

print("occurence of 5=",t.count(5))
print("length of tuple=",len(t))

b=list(t)
print("tuple to list=",list(t))
b.append(90)
print(b)

print(max(t))
print(min(t))

print("sum of the element",sum(b))

t=(20,40,50,60)
print(t)
choice=int(input("enter number to serch:"))
if choice in t:
    print(choice,"element is present in tuple")
else:
    print(choice,"element nit present in tuple")


    
#t=("s",7,1,2.5)
#a, b, c, d = t 
#print("a=", a, "b=", b, "c=", c, "d=", d)

t=(20,30,40,(80,90),20,40)
print(t)
