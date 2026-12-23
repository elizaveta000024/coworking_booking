
from src.models import Room, Booking


class BookingManager:
    def __init__(self) -> None:
        # Все переговорные
        self.rooms: list[Room] = []
        # Оформленые заказы
        self.bookings: list[Booking] = []

    def add_room(self, room: Room):
        for item in self.rooms:
            if item.name.lower() == room.name.lower():
                raise ValueError("Одинаковые названия комнат")
        self.rooms.append(room)

    def add_booking(self, booking: Booking):
        if booking.room not in self.rooms:
            raise ValueError("Такой комнаты не существует")
        for item in self.bookings:
            if item.room == booking.room:
                if booking.start_time < item.end_time and booking.end_time > item.start_time:
                    raise ValueError('Комната уже занята')
        self.bookings.append(booking)

    def get_use_status(self):
        uniques_rooms = {item.room.name for item in self.bookings}
        count_rooms = len(uniques_rooms)
        all_times_bookings = sum(item.get_duration_hours()
                                 for item in self.bookings)
        return {
            'used_rooms': count_rooms,
            'total_hours': all_times_bookings
        }
