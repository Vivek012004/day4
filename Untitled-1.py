students = {
    "vivek" : 98,
    "chandu" : 97,
    "vismaya" : 22
}
print("vivek's grade:", students["vivek"])
students["hithesh"]=95
students["chandu"]=90
print("/n Student grades:")
for name, grade in students.items():
    print(name, ":", grade)
if "chandu" in students:
    print("\nChandu is in the dictionary")
del students["vismaya"]
print("\nFinal Dictionary:")
print(students) 
