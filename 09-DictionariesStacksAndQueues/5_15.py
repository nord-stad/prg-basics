import json

student = {
    "name": "Barbara",
    "age": 21,
    "student": True,
    "interests": ["reading", "swimming"],
    "address": {"city": "Kraków", "zip": "30-001"}
}

json_text = json.dumps(student, indent=4, ensure_ascii=False)
print('JSON text:')
print(json_text)

with open('student.json', 'w', encoding='utf-8') as file:
    json.dump(student, file, indent=4, ensure_ascii=False)

with open('student.json', 'r', encoding='utf-8') as file:
    loaded = json.load(file)

print()
print('Read back from student.json:')
print('Name:', loaded["name"])
print('City:', loaded["address"]["city"])
print('First interest:', loaded["interests"][0])
