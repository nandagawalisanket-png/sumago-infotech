#control flow statements
#if, if-else ,nested if ,if-elif-elseladder


""" if syntax:-
if condition:
    statement

example:-
age=18
if age>18:
    print("eligible")


if else syntax:-
    if condition:
        statement
    else:
        statement """


""" book_name=input("Enter book name:-")
copies=int(input("Enter number of copies- "))
if copies>0:
    print("you can issue book")
else:    
    print("you cannot issue book")

 """


""" days_late = int(input("Enter number of days late:-"))
fine_per_day = 5
fine = days_late * fine_per_day
print("Fine Amount = ₹", fine) """

fine = float(input("Enter fine amount: "))
premium = input("Is the member premium? (yes/no): ")
if premium.lower() == "yes":
    discount = fine * 0.20
    final_fine = fine - discount
else:
    final_fine = fine
print("Final Fine Amount:", final_fine)