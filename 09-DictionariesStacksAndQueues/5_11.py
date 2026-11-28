import json

file_name = 'voting.json'

# Read the contents of the json file
try:
    with open(file_name, 'r', encoding='utf-8') as file:
        votes = json.load(file)
except FileNotFoundError:
    votes = {}

# Vote for a person
person_name = input('Name of the person you are voting for: ').strip()

if person_name in votes:
    votes[person_name] += 1
else:
    votes[person_name] = 1

# Save voting data to json file
with open(file_name, 'w', encoding='utf-8') as file:
    json.dump(votes, file, indent=4, ensure_ascii=False)

print()
print('CURRENT RESULTS')
for name, count in votes.items():
    print(f"{name}: {count}")