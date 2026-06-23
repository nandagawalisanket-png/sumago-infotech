""" s={ "apple", "mango", "orange"}
print(s)

colour={"red","white","orange","black"}
print(colour)
print("number of element=",len(colour))

set={20,30,40}
set.add(90)
print(set)
stro1
set={"python","java"}
set.add("C++")
set.add("javascript")
print(set)

n={100,200,300,400}
n.remove(300)
print(n)

#f={"apple","mango","banana"}
#print(f)
#choice=(input("enter fruit to serch:"))
#if choice in f:
 #   print(choice,"element is present in set")
#else:
 #   print(choice,"element nit present in set")

set1={19,90,78,65,76}
set1.clear()
print(set1)

a={1,2,3,4}
b={3,4,5,6}
c=a.union(b)
print(c)

a={10,20,30,40}
b={30,40,50,60}
c=a.intersection(b)
print(c)

a={1,2,3,4}
b={3,4,5,6}
c=a.difference(b)
print(c)

a={1,2,3,4}
b={3,4,5,6}
c=a.symmetric_difference(b)
print(c)

a={10,20,30,10,20,40,50}
print(a)

java={"shruti","shreya","bharat","pranita","samiksha"}
python={"shruti","shreya","bharat","sanket","lavanya"}
c=java.intersection(python)
print(c)

a={1,2}
b={1,2,3,4,5}
if a.issubset(b):
    print("a is subset of b:")
else:
    print("a is  not subset of b:")

a={1,2}
b={1,2,3,4,5}
if a.issuperset(b):
    print("a is superset ofb:")
else:
    print("a is not supersetof b:")
 """

={"mobile","tab","keyboard","mouse"}
stro2={"mobile","laptop","mouse", }
print("product=", stro1.intersection(stro2))


monday = {"Amit", "Rahul", "Sneha", "Priya", "Kiran"}
tuesday = {"Rahul", "Sneha", "Kiran", "Anjali", "Rohit"}
both_days = monday & tuesday
print("Present on both days:", both_days)
at_least_one = monday | tuesday
print("Present on at least one day:", at_least_one)
only_monday = monday - tuesday
print("Present only on Monday:", only_monday)
only_tuesday = tuesday - monday
print("Present only on Tuesday:", only_tuesday)
exactly_one = monday ^ tuesday
print("Present on exactly one day:", exactly_one)


#sentence = input("Enter a sentence: ")
#unique_words = set(sentence.split())
#print("Unique words:", unique_words)


numbers=[10,20,30,40,50,50,60]

unique_numbers = list(set(numbers))
unique_number.sort()
if len(unique_numbers)=2:
      print("Second lagest unique_number:",unique_numbers[-2])
else:
      print("No second largest unique number exists.")


