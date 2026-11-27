original_file = 'healthy_lifestyle.txt'
target_file = 'copy_healthy_lifestyle.txt'

with open(original_file, 'r', encoding='utf-8') as file:
    content = file.read()

with open(target_file, 'w', encoding='utf-8') as file:
    file.write(content)

print('The file', original_file, 'has been copied to', target_file)