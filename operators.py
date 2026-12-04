print(5+3)
print(5-3)
print(5*3)
print(5/3)
print(5//3)
print(5%3)
print(5**3)

#assignment operator
x=1
x=x+5 #x=6
  #shortcut for this x = x + 5 is
  #x+=5
print(x)

x=x-1
#x-=1
print(x)

x=x*5
#x*=5
print(x)
#x/=5 , x**5 

#operators precedence
#() > ** > * / // % > + -

#comparison operators
#>,<,>=,<=,==,!=
print(5>3)
print(5<3)
print(5>=3)
print(5<=3)
print(5==3)
print(5!=3)

#logical operators
#OR , AND , NOT
stt1 = 3>5
stt2 = 5>3
print(stt1 or stt2) #print(3>5 or 5>3)

print(stt1 and stt2) #print(3>5 and 5>3)

print(not stt1)

print(not stt2)

#conditional operators
#if-else statement
age=23
if age>=18:
    print("ADULT")
else:
    print("NOT ADULT")