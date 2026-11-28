history = []          # stack of visited websites
current_page = None   # the website currently displayed

while True:
    command = input('Enter website (b = Back, q = Quit): ').strip()

    if command == 'q':
        break

    elif command == 'b':
        if history:
            current_page = history.pop()     # take the last visited site from the stack
            print('Back to:', current_page)
        else:
            print('No previous website.')

    elif command != '':
        if current_page is not None:
            history.append(current_page)     # remember the current site on the stack
        current_page = command
        print('Visiting:', current_page)

    print('History:', history)
    print()
