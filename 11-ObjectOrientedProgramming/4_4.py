from ebook import EBook

def main():
    book = EBook('Solaris', 'Stanisław Lem', 288)
    book.open()
    book.show_status()
    print()
    book.read_pages(5)
    book.show_status()
    print()
    book.close()
    book.read_pages(3)

if __name__ == "__main__":
    main()
