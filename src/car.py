from .vehicle import Vehicle


class Car(Vehicle):
    """A car available for rent.

    Adds seating capacity. Cars with 6 or more seats are treated as SUVs
    / large vehicles and incur an extra per-day surcharge.
    """

    SUV_SEAT_THRESHOLD = 6
    SUV_SURCHARGE_PER_DAY = 300.0

    def __init__(self, vehicle_number: str, brand: str, base_price_per_day: float, seats: int):
        super().__init__(vehicle_number, brand, base_price_per_day)
        if seats <= 0:
            raise ValueError("seats must be a positive integer")
        self._seats = seats

    @property
    def seats(self) -> int:
        return self._seats

    def vehicle_type(self) -> str:
        return "Car"

    def calculate_rental(self, days: int) -> float:
        if days <= 0:
            raise ValueError("days must be a positive integer")

        cost = self.base_price_per_day * days
        if self._seats >= self.SUV_SEAT_THRESHOLD:
            cost += self.SUV_SURCHARGE_PER_DAY * days
        return round(cost, 2)

    def display_details(self) -> str:
        return f"{super().display_details()} | Seats: {self._seats}"
