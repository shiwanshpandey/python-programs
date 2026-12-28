#Dictionary

marks={"Math": 96,"Physics": 87,"Chemistry": 94}

print(marks, type(marks))

#for acces specific marks

print(marks["Physics"])

#dictionary is mutable

marks["Physics"]=95

print(marks["Physics"])

#loops

for key in marks:
    print(key, marks[key])