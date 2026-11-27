import csv

GENRE_FILES = {
    'Fantasy': 'books_fantasy.txt',
    'Historical': 'books_historical.txt',
    'Romance': 'books_romance.txt',
    'Classic': 'books_classic.txt'
}

def read_books(file_name):
    with open(file_name, 'r', encoding='utf-8', newline='') as file:
        reader = csv.reader(file)
        header = next(reader)
        books = []
        for row in reader:
            books.append(row)
    return header, books


def filter_by_genre(books, genre_column, genre):
    selected = []
    for book in books:
        if book[genre_column] == genre:
            selected.append(book)
    return selected


def save_books(file_name, header, books):
    with open(file_name, 'w', encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(books)


header, books = read_books('books.csv')
genre_column = header.index('Genre')

for genre, file_name in GENRE_FILES.items():
    selected = filter_by_genre(books, genre_column, genre)
    save_books(file_name, header, selected)
    print(genre, '-->', file_name, '(' + str(len(selected)) + ' books)')