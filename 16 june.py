#function
# non parameterise function
""" def student():
    name='raj'
    age=16
    print(f"name is {name}") 
    print(f"age is {age}")
student() """
#parameterie function
""" def student(name,age):
    print(f"name is {name}")
    print(f"age is {age}")
    
#student('sham',15)

#position
student(13,'ram') """

#keyword
""" student (age=20,name='john'):
 """
""" def calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b != 0:
            return a / b
        else:
            return "Division by zero is not allowed"
    else:
        return "Invalid operator"

# Example
print(calculator(10, 5, '+'))  # 15
print(calculator(10, 5, '-'))  # 5
print(calculator(10, 5, '*'))  # 50
print(calculator(10, 5, '/'))  # 2.0 """

""" n=int(input("Enter number of items:"))
a=0
b=1
count=0
while count<n:
    print(a,end="")
    c=a+b
    a=b
    b=c
    count+=1 """


""" def char_frequency(s):
    freq = {}
    for ch in s:
        if ch in freq:
            freq[ch] += 1
        else:
            freq[ch] = 1
    return freq

# Example
text = "hello"
print(char_frequency(text)) """


""" def sort_dict_by_value(d):
    return dict(sorted(d.items(), key=lambda item: item[1]))

# Example
data = {'a': 3, 'b': 1, 'c': 2}

result = sort_dict_by_value(data)
print(result)
  """""" 

def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)
num1=int(input("Enter first number:"))
num2=int(input("Enter second number:"))
print("GCD =",gcd(num1,num2))
# Example
print(gcd(48, 18)) """

 
""" def anagram(s1,s2):
    if sorted (s1)==sorted(s2):
         print(s1,",",s2,",","are anagrams")
    else:
         print(s1",",s2,",","are not anagrams")
s1,s2 =input("enter Two strings:-").spli()
anagram(s1,s2)            """