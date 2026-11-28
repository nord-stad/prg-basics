import json

favourite = {
    "type": "book",
    "title": "Wiedźmin: Ostatnie życzenie",
    "author": "Andrzej Sapkowski",
    "year": 1993,
    "genre": "fantasy",
    "pages": 332,
    "main_character": "Geralt z Rivii",
    "read_again": True
}

file_name = 'favourite.json'

with open(file_name, 'w', encoding='utf-8') as file:
    json.dump(favourite, file, indent=4, ensure_ascii=False)

print('Data has been written to', file_name)