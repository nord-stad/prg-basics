import json

def read_reservations(file_name):
    with open(file_name, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data['reservations']

def count_rooms(reservations):
    rooms = set()
    for reservation in reservations:
        rooms.add(reservation['room_number'])
    return len(rooms)

def reservation_value(reservation):
    return reservation['price_per_night'] * reservation['nights']

def count_reservations(reservations, paid):
    count = 0
    for reservation in reservations:
        if reservation['paid'] == paid:
            count += 1
    return count

def total_value(reservations, paid):
    total = 0
    for reservation in reservations:
        if reservation['paid'] == paid:
            total += reservation_value(reservation)
    return total

def print_summary(reservations):
    print('RESERVATIONS SUMMARY')
    print('====================')
    print('Number of rooms:', count_rooms(reservations))
    print('Number of paid reservations:', count_reservations(reservations, True))
    print('Number of unpaid reservations:', count_reservations(reservations, False))
    print(f"Total value of paid reservations: {total_value(reservations, True):.2f}")
    print(f"Total value of unpaid reservations: {total_value(reservations, False):.2f}")

reservations = read_reservations('reservations.json')
print_summary(reservations)