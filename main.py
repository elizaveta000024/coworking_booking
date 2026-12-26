from datetime import datetime
from src.models import Room, Booking
from src.manager import BookingManager
from src.storage import save_rooms, give_rooms, save_bookings, give_bookings
manager = BookingManager()
manager.rooms = give_rooms()
manager.bookings = give_bookings()
while True:
    print('1. Показать все команды')
    print('2.Добавить комнату')
    print('3.Забронировать комнату')
    print('4.Показать все брони')
    print('5.Выход из программы')
    user_input = int(input('Введите команту'))
    if not user_input.strip():
        raise ValueError("Введите номер команды")
    # Обработка 1 команды
    if user_input == 1:
        if not manager.rooms:
            print('Комант пока нет')
        else:
            for item in manager.rooms:
                print(item)
    # Обработка 2 команды
    try:
        user_room = input('Введите название команты')
        user_capacity = int(input('Введите число вместимости'))
        user_price = int(input('Введите цену за час'))
        room = Room(user_room, user_capacity, user_price)
        manager.add_room(room)

    except ValueError as e:
        print(f"Ошибка {e}")

    # Обработка 3 команды
