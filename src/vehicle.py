from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class representing a generic rentable vehicle.

    Concrete vehicle types (Car, Bike, ...) must implement
    ``calculate_rental`` and ``vehicle_type``.
    """

    def __init__(self, vehicle_number: str, brand: str, base_price_per_day: float):
        if not vehicle_number:
            raise ValueError("vehicle_number is required")
        if not brand:
            raise ValueError("brand is required")
        if base_price_per_day < 0:
            raise ValueError("base_price_per_day cannot be negative")

        self._vehicle_number = vehicle_number
        self._brand = brand
        self._base_price_per_day = base_price_per_day
        self._is_rented = False

    @property
    def vehicle_number(self) -> str:
        return self._vehicle_number

    @property
    def brand(self) -> str:
        return self._brand

    @property
    def base_price_per_day(self) -> float:
        return self._base_price_per_day

    @property
    def is_rented(self) -> bool:
        return self._is_rented

    def mark_rented(self) -> None:
        self._is_rented = True

    def mark_returned(self) -> None:
        self._is_rented = False

    @abstractmethod
    def calculate_rental(self, days: int) -> float:
        """Calculate the total rental cost for the given number of days."""
        raise NotImplementedError

    @abstractmethod
    def vehicle_type(self) -> str:
        """Human readable vehicle type, e.g. 'Car' or 'Bike'."""
        raise NotImplementedError

    def display_details(self) -> str:
        status = "Rented" if self._is_rented else "Available"
        return (
            f"[{self.vehicle_type()}] {self._vehicle_number} - {self._brand} "
            f"| Rs.{self._base_price_per_day:.2f}/day | {status}"
        )

    def __str__(self) -> str:
        return self.display_details()
