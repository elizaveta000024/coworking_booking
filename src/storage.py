from src.models import Room, Booking
from datetime import datetime

DATE_FORMAT = '%Y-%m-%d %H:%M'


def save_rooms(rooms: list[Room], filename: str = "rooms.txt"):
    """Сохранение результатов"""

    with open(filename, 'w', encoding='utf-8') as file:
        for item in rooms:
            file.write(f'{item.name};{item.capacity};{item.price_per_hour}\n')


def give_rooms():
    """Возвращение результатов"""

    rooms = []
    try:
        with open("rooms.txt", 'r', encoding='utf-8') as file:
            lines = [item.strip().split(';') for item in file]
            for name, capacity, price in lines:
                rooms.append(Room(name, int(capacity), float(price)))
    except FileNotFoundError:
        pass
    return rooms


def save_bookings(books: list[Booking], filename: str = 'bookings.txt'):
    """Сохранение брони"""

    with open(filename, 'w' encoding='utf-8') as file:
        for item in books:
            start = item.start_time.strftime(DATE_FORMAT)
            end = item.start_time.strftime(DATE_FORMAT)
            file.write(
                f'{item.room.name};{item.client_name};{start};{end}\n')


def give_bookings(books: list[Booking], filename: str = 'bookings.txt'):
    bookings: list[Booking] = []
    rooms_by_name = {room.name: room for room in rooms}
    try:
        with open('bookings.txt', 'r', encoding='utf-8') as file:
            for line in file:
                if not line.strip():
                    continue
                room_name, client_name, start_str, end_str = line.strip().split(';')
                room = rooms_by_name.get(room_name)
                if room:
                    start_time = datetime.strptime(start_str, DATE_FORMAT)
                    end_time = datetime.strptime(end_str, DATE_FORMAT)
                    bookings.append(
                        Booking(room, client_name, start_time, end_time))
    except FileNotFoundError:
        pass
    return bookings
