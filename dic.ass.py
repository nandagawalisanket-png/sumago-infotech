""" dict1={
    'name':'john','age':'25', 'city':'mumbai','course':'computer'
}
print(dict1)
print(dict1['name'])
print(dict1['course'])
dict1['email']="amit@gamail.com"
print(dict1)
dict1['age']="20","21"
print(dict1)
dict1.popitem()
print(dict1)
print(len(dict1))

dict1={
    'name':'john','age':'25', 'city':'mumbai','course':'computer'
}
if "salary" in dict1:
    print("salary is present in dict")
else:
    print("salary not  present in dict")

    print(dict1.keys())

    print(dict1.values())

    for key ,value in  dict1.items():
        print(key ,":",value)

student={
    "shruti":90,
    "shreya":89,
    "bharat":93
}
highest=max(student,key=student.get)
lowest=min(student,key=student.get)
print("highest:-",student[highest])
print("lowest:-",student[lowest])

print(sum(student.values()))

dict1.update(student)
print(dict1)

square={}
for i in range(1,11):
    square[i]=i*i
print(square)

numbers="shruti"
freq={}
for i in numbers:
    freq[i]=numbers.count(i)
print(freq)


student={
    "shruti":90,
    "shreya":89,
    "bharat":93
}
swap={}
for value,key in  student.items():
        print(value ,":",key)

data={1:'shruti',2:{'a':'python','b':'css'}}
print(data)

numbers="shruti nanadagawali"
freq={}
for i in numbers:
    freq[i]=numbers.count(i)
print(freq)

dict1={
    'name':'john','age':'25', 'city':'mumbai','course':'computer'
}
dict1['email']="amit@gamail.com"
dict1['city']='nashik'
dict1.popitem()
print(dict1) """


marks = int(input("Enter marks: "))
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B"
elif marks >= 60:
    grade = "C"
elif marks >= 50:
    grade = "D"
else:
    grade = "F"
print("Grade:", grade)

d = {'c': 3, 'a': 1, 'b': 2}
print("By Key:", dict(sorted(d.items())))
""" print("By Value:", dict(sorted(d.items(), key=lambda x: x[1])))
 """

""" d = {
    'a': 10,
    'b': 20,
    'c': 10,
    'd': 30,
    'e': 20
}
duplicates = []
for value in d.values():
    if list(d.values()).count(value) > 1 and value not in duplicates:
        duplicates.append(value)
print("Duplicate values:", duplicates)


salary = {
    "John": 50000,
    "Alice": 60000,
    "Bob": 45000,
    "Emma": 70000
}
highest_salary = max(salary.values())
lowest_salary = min(salary.values())
average_salary = sum(salary.values()) / len(salary)
print("Highest Salary:", highest_salary)
print("Lowest Salary:", lowest_salary)
print("Average Salary:", average_salary)


products = {
    "Laptop": 50000,
    "Mouse": 500,
    "Keyboard": 1500,
    "Monitor": 12000
}
total_bill = sum(products.values())
most_expensive = max(products, key=products.get)
least_expensive = min(products, key=products.get)
print("Total Bill:", total_bill)
print("Most Expensive Product:", most_expensive, "-", products[most_expensive])
print("Least Expensive Product:", least_expensive, "-", products[least_expensive])

 """