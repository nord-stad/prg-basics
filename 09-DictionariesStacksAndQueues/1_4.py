person = {
    "name": "Marek",
    "surname": "Banach",
    "age": 25,
    "hobby": ["swimming", "excursions"],
    "married": True,
    "phone": {"landline": "123444321", "mobile": "777888999"}
}

print('TYPES OF VALUES')
for key, value in person.items():
    print(key, '->', type(value).__name__)
print()

print('1. Name:', person["name"])

print('2. Hobby:', person["hobby"])

print('3. Dictionary:', person)

person["surname"] = "Nowak"
person["married"] = not person["married"]
person["gender"] = "male"
person["hobby"].append("bicycle")
person["phone"]["work"] = "313131444"

print()
print('9. Dictionary after changes:')
for key, value in person.items():
    print(f"{key} : {value}")