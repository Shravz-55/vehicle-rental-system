from .vehicle import Vehicle


class Bike(Vehicle):
    """A bike available for rent.

    Adds engine capacity (cc). Bikes over 350cc incur a per-day surcharge.
    Rentals of 7 days or more receive a 10% discount on the total cost.
    """

    HIGH_CC_THRESHOLD = 350
    HIGH_CC_SURCHARGE_PER_DAY = 150.0
    WEEKLY_DISCOUNT_DAYS = 7
    WEEKLY_DISCOUNT_RATE = 0.10

    def __init__(self, vehicle_number: str, brand: str, base_price_per_day: float, engine_cc: int):
        super().__init__(vehicle_number, brand, base_price_per_day)
        if engine_cc <= 0:
            raise ValueError("engine_cc must be a positive integer")
        self._engine_cc = engine_cc

    @property
    def engine_cc(self) -> int:
        return self._engine_cc

    def vehicle_type(self) -> str:
        return "Bike"

    def calculate_rental(self, days: int) -> float:
        if days <= 0:
            raise ValueError("days must be a positive integer")

        cost = self.base_price_per_day * days
        if self._engine_cc > self.HIGH_CC_THRESHOLD:
            cost += self.HIGH_CC_SURCHARGE_PER_DAY * days
        if days >= self.WEEKLY_DISCOUNT_DAYS:
            cost -= cost * self.WEEKLY_DISCOUNT_RATE
        return round(cost, 2)

    def display_details(self) -> str:
        return f"{super().display_details()} | Engine: {self._engine_cc}cc"
