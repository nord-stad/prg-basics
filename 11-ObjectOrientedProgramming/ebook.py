class EBook:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        self.is_open = False

    def open(self):
        self.is_open = True
        print(f'The book "{self.title}" is open.')

    def close(self):
        self.is_open = False
        print(f'The book "{self.title}" is closed.')

    def next_page(self):
        if not self.is_open:
            print('The book is closed. Open it first.')
        elif self.current_page < self.pages:
            self.current_page += 1
        else:
            print('This is the last page.')

    def previous_page(self):
        if not self.is_open:
            print('The book is closed. Open it first.')
        elif self.current_page > 1:
            self.current_page -= 1
        else:
            print('This is the first page.')

    def read_pages(self, number_of_pages):
        if not self.is_open:
            print('The book is closed. You cannot read it.')
            return
        for i in range(number_of_pages):
            self.next_page()
        print(f'You have read {number_of_pages} pages.')

    def show_status(self):
        print(f'Title:        {self.title}')
        print(f'Author:       {self.author}')
        print(f'Pages:        {self.pages}')
        print(f'Current page: {self.current_page}')
        print(f'Status:       {"open" if self.is_open else "closed"}')
