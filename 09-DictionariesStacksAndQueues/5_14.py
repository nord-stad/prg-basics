import queue

customers = queue.Queue()
next_ticket = 1

while True:
    print('1. New customer (take a ticket)')
    print('2. Serve next customer')
    print('0. Quit')
    option = input('Select an option: ')
    print()

    if option == '1':
        customers.put(next_ticket)
        print(f'Your ticket number is {next_ticket}. '
              f'Customers waiting: {customers.qsize()}')
        next_ticket += 1

    elif option == '2':
        if customers.empty():
            print('No customers waiting.')
        else:
            ticket = customers.get()
            print(f'Now serving ticket number {ticket}. '
                  f'Customers still waiting: {customers.qsize()}')

    elif option == '0':
        break

    else:
        print('Unknown option. Please select 1, 2 or 0.')

    print()