from dataclasses import dataclass

from .vehicle import Vehicle


@dataclass
class RentalRecord:
    """Represents a single rental transaction."""

    vehicle: Vehicle
    customer_name: str
    days: int
    total_cost: float

    def receipt(self) -> str:
        return (
            f"Receipt: {self.customer_name} rented {self.vehicle.vehicle_type()} "
            f"{self.vehicle.vehicle_number} ({self.vehicle.brand}) for {self.days} day(s). "
            f"Total: Rs.{self.total_cost:.2f}"
        )
