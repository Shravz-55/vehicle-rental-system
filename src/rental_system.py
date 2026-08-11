from typing import Dict, List

from .exceptions import (
    VehicleAlreadyExistsError,
    VehicleNotFoundError,
    VehicleUnavailableError,
)
from .rental import RentalRecord
from .vehicle import Vehicle


class RentalSystem:
    """Manages a fleet of vehicles and their rental transactions."""

    def __init__(self):
        self._fleet: Dict[str, Vehicle] = {}
        self._history: List[RentalRecord] = []

    def add_vehicle(self, vehicle: Vehicle) -> None:
        if vehicle.vehicle_number in self._fleet:
            raise VehicleAlreadyExistsError(
                f"Vehicle {vehicle.vehicle_number} already exists in the fleet"
            )
        self._fleet[vehicle.vehicle_number] = vehicle

    def _get_vehicle(self, vehicle_number: str) -> Vehicle:
        vehicle = self._fleet.get(vehicle_number)
        if vehicle is None:
            raise VehicleNotFoundError(f"No vehicle found with number {vehicle_number}")
        return vehicle

    def rent_vehicle(self, vehicle_number: str, customer_name: str, days: int) -> RentalRecord:
        vehicle = self._get_vehicle(vehicle_number)
        if vehicle.is_rented:
            raise VehicleUnavailableError(f"Vehicle {vehicle_number} is already rented")

        cost = vehicle.calculate_rental(days)
        vehicle.mark_rented()

        record = RentalRecord(
            vehicle=vehicle, customer_name=customer_name, days=days, total_cost=cost
        )
        self._history.append(record)
        return record

    def return_vehicle(self, vehicle_number: str) -> None:
        vehicle = self._get_vehicle(vehicle_number)
        vehicle.mark_returned()

    def list_all_vehicles(self) -> List[Vehicle]:
        return list(self._fleet.values())

    def list_available_vehicles(self) -> List[Vehicle]:
        return [v for v in self._fleet.values() if not v.is_rented]

    def rental_history(self) -> List[RentalRecord]:
        return list(self._history)
