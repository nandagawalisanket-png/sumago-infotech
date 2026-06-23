name='python'
print("name is ",name)
print(name[-6])
print(name[6:2])

name='python'
print(name is 'python')
print(len(name))
print(name.upper())
print(name.lower())
print(name.rstrip())

vowels=['a','e','i','o','u']
print(vowels)
print(len(vowels))

#name = input("Enter  a string: ")
#character = input("Enter a  character: ")
#count = name.count(character)
#print("the character", character,"appared",count,"times in the string ",name)

#string = input("Enter a string: ")
#result = string.replace(" ", "")
#print("String after removing spaces:", result)

#s = input("Enter a string: ")
#for ch in set(s):
    #print(ch, ":", s.count(ch))

#s = input("Enter a string: ")
#if s == s[ ::-1]:
#    print("String is a palindrome")
#else:
#    print("String is not a palindrome")


#name = 'character'
#print(name is "character")
#print(len(name

#s = input("Enter the main string: ")
#sub = input("Enter the substring: ")
#index = s.find(sub)
#if index != -1:
#print("First occurrence at index:", index)
#   print("Substring not found ")

#s1 = input("Enter a string: ")
#if s1.startswith("hello") and s1.endswith("!"):
  #   print("The string starts with 'hello' and ends with '!'")
#else:
 #    print("Condition not satisfied")

#string = input("Enter the main string: ")
#substring = input("Enter the substring: ")

#index = string.find(substring)

#if index != 2:
 #   print("Substring found at index:", index)
#else:
 #   print("Substring not found")


string = input("Enter a string: ")

digits = " 2"

for ch in string:
    if ch.isdigit():
        digits += ch

print("Digits:", digits)