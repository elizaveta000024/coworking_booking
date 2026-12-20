from datetime import datetime
from src.models import Room, Booking


class BookingManager:
    def __init__(self) -> None:
        self.rooms: list[Room] = []
        self.bookings: list[Booking] = []

    def add_room(self, room: Room):
        for item in self.rooms:
            if item.name.lower() == room.name.lower():
                raise ValueError("Одинаковые названия комнат")
            self.rooms.append(room)
