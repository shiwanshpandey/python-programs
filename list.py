#list

list = [98,99,97,93,'A',92.5]

print(list, type(list))

#length of list

print(len(list))

#index concept

print(list[0])

#for reverse order
print(list[-1])

#slicing a list  --- list[starting index:ending index]

print(list[0:3])

#loop in list

for marks in list:
    print(marks)

#add some thing in the end

list.append(50)
print(list)

#to insert something in end

list.insert(0,50)
print(list)

#checking a num is there in list or not

print(97 in list)

#clear a lsit

list.clear()
print(list)

