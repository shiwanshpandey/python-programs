#range concept
nums = range(5)

print(nums)

#1 to 5
range(1,6)
print(range(1,6))

#while loop
i=1
while i<=8:
    print("HELLO WORLD!")
    i += 1


#triangle pattern
n=1
while n<=8:
    print(n * "*")  #jab bhi ek integer me ek string mltiply hoti hai to vo string utni bar print ho jati hai jitna integer ki value hai
    n += 1


#reverse triangle pattern
n=8
while n>=1:
    print(n * "*")
    n -= 1


#FOR LOOP
nums = range(5)

for i in nums:
    print(i)
#or
for i in range(5):
    print(i)
#1 to 5
for i in range(1 , 6):
    print(i)