print("WELCOME TO STUDENT DASHBOARD")

marks=int(input("Enter your marks: "))
print("Your marks are: ",marks)


if marks>=90:
    print('A+')
elif marks>=80:
    print('A')
elif marks>=60:
    print('B')
elif marks>=50:
    print('C')
elif marks>=33:
    print('D')
else:
    print("FAIL")


print("THANK YOU FOR USING STUDENT DASHBOARD")
