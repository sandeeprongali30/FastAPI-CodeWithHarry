def get_full_name(fullName: str, lastName: str):
    if(fullName != None):
        fullName = fullName.title()
    fullname = fullName + " " + lastName
    return fullname

def get_name_with_age(name: str, age: int):
    nameWithAge = "Age of " + name + " is " + str(age)
    return nameWithAge

def process_items(items: list[str]):
    for item in items:
        print(item.capitalize())

fName = "saNdEEp"
lName = "RonnGali"

print(get_full_name(fName, lName))

name = "Sandeep"
age = 28

print(get_name_with_age(name,age))

lst = ["asd", "qwe", "rty", "uio", "fgh"]

process_items(lst)
