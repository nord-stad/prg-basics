file_name = input('File name: ')

try:
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.read()
except FileNotFoundError:
    print('Error: the file', file_name, 'does not exist.')
except UnicodeDecodeError:
    print('Error: the file', file_name, 'is not a UTF-8 text file.')
else:
    lines = len(content.splitlines())
    characters = len(content)
    words = len(content.split())

    print('Number of lines:', lines)
    print('Number of characters:', characters)
    print('Number of words:', words)