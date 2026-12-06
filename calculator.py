a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
print("Select operation:")
print("1.Addition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
print("5.remainder")
print("6.power")
choice=int(input("Enter choice: "))
if choice==1:
    print(a+b)
elif choice==2:
    if a>b:
        print(a-b)
    else:
        print(b-a)
elif choice==3:
    print(a*b)
elif choice==4:
    if b==0:
        print("Division by zero is not allowed")
    else:
        print(a/b)
elif choice==5:
    if b==0:
        print("Division by zero is not allowed")
    else:
        print(a%b)
elif choice==6:
    print(a**b)


print("Thank you for using the calculator")
