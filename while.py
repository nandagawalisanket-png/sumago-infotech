""" #1
c=1
while c<=10:
    print(c)
    c+=1 """

""" #2
i=1
while i<=50:
    if i%2!=0:
        print(i)
    i+=1
 """

#4
""" i = 1
sum = 0
while i <=10:
    sum = sum + i
    i = i + 1
print(sum) """
#4
""" a =int(input("enter the number:"))
i = 1
while i<=10:
    print(a,"x",i,"=",a*i)
    i=i+1
 """
#5
""" num = int(input("enter the number:"))
count = 0
while num >0:
    num = num//10
    count=count +1
    print("number of digit=",count) """

#6
""" no = int(input("enter the number:"))
rev = 0
while(no>0):
    digit=no%10
    rev=rev*10+digit
    no=no//10
print("reverse of is=",rev)    
 """

#7
""" no=int(input("enter the number:"))
fact=1
i=1
while(i<=no):
    fact=fact*i
    i=i+1
print("factorial is =",fact)     """

#break,pass,continue
#1
# i = 1
# while i <= 10:
#     if i == 6:
#         break
#     print(i)
#     i=i+1

#2
""" i = 1
while i <= 10:
    if i == 5:
       i+=1
       continue
    print(i)
    i=i+1 """
#3
""" i=1
while i<=20:
    if i%2==0:
        i+=1
        continue
    print(i)
    i=i+1
 """

#4
""" list=[10,20,30,40,50]
num=int(input("enter a number to search:"))
print(list)
i=0
while i<len(list):
    if list[i]==num:
        print("number found at the index",i)
        break
    i+=1
    if i==len(list):
        print("element not found in") """

#5
""" while True:
    num=int(input("enter an number (0 to stop):"))
    if num==0:
        print("loop stopped")
        break
    print("you enterd",num)
 """
#6
""" i=1
while i<=10:
    if(i%3==0):
        pass
    print(i)
    i+=1 """

#7
""" password="Admin@123"
while True:
    pass1=input("entered password:")
    if(pass1==password):
        print("you entered correct password")
        break
    else:
        print("you enterd wrong password") """

#8
""" count=0
while True:
    num=int(input("enter number (0 to stop):"))
    if num==0:
        break
    count=count+1
    print("total number entered=",count) """

#9
""" balance = 10000
while True:
    print("\n----- ATM MENU -----")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        print("Current Balance:", balance)
    elif choice == 2:
        amount = int(input("Enter amount to deposit: "))
        balance += amount
        print("Amount deposited successfully.")
    elif choice == 3:
        amount = int(input("Enter amount to withdraw: "))
        if amount <= balance:
            balance -= amount
            print("Please collect your cash.")
        else:
            print("Insufficient balance.")
    elif choice == 4:
        print("Thank you for using the ATM.")
        break
    else:
        print("Invalid choice. Please try again.") """

#10

""" print("Using break:")
i = 1
while i <= 10:
    if i == 5:
        break
    print(i)
    i += 1

print("\nUsing continue:")
i = 0
while i < 10:
    i += 1
    if i == 5:
        continue
    print(i)


print("\nUsing pass:")
i = 1
while i <= 5:
    if i == 3:
        pass   # Does nothing
    print(i)
    i += 1 """