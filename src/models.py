from datetime import datetime
# Скидка для бронирования
DISCONT = 0.9


class Room:
    def __init__(self, name: str, capacity: int, price_per_hour: int):
        self.name = name
        self.capacity = capacity
        self.price_per_hour = price_per_hour
        if not self.name.strip() or self.capacity <= 0 or self.price_per_hour <= 0:
            raise ValueError(
                "Цена или вместимость равна 0 либо не передано имя")

    def __str__(self):
        return f("Переговорная {self.name} (до {self.capacity} чел) -- {self.price_per_hour} руб/час")


class Booking:
    def __init__(self, room: Room, client_name: str, start_time: datetime, end_time: datetime):
        self.room = room
        self.start_time = start_time
        self.end_time = end_time
        self.client_name = client_name
        if self.room.name == " " or end_time <= start_time:
            raise ValueError('Ошибка времени или не передано имя')

    def get_duration_hours(self) -> float:
        """Вычисляет продолжительность бронирования в часах"""
        time_difference = self.end_time-self.start_time
        time_difference_sec = time_difference.total_seconds()
        return time_difference_sec / 3600

    def get_total_price(self) -> float:
        """Расчитывает итоговую сумму с учетом скидки"""
        get_hours = self.get_duration_hours()
        if get_hours >= 3:
            total_price = self.room.price_per_hour*get_hours*DISCONT
        else:
            total_price = self.room.price_per_hour*get_hours
        return round(total_price, 2)

    def __str__(self):
        return (
            f'Бронь: переговорная {self.room.name} | Клиент: {self.client_name} |'
            f'Время: {self.start_time} - {self.end_time}|'
            f'Итого: {self.get_total_price()}'
        )
