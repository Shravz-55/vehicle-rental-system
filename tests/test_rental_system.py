import unittest

from src.car import Car
from src.exceptions import (
    VehicleAlreadyExistsError,
    VehicleNotFoundError,
    VehicleUnavailableError,
)
from src.rental_system import RentalSystem


class TestRentalSystem(unittest.TestCase):
    def setUp(self):
        self.system = RentalSystem()
        self.car = Car("C1", "Maruti Swift", 1200.0, seats=5)
        self.system.add_vehicle(self.car)

    def test_add_duplicate_vehicle_raises(self):
        with self.assertRaises(VehicleAlreadyExistsError):
            self.system.add_vehicle(Car("C1", "Another Car", 1000.0, seats=4))

    def test_rent_unknown_vehicle_raises(self):
        with self.assertRaises(VehicleNotFoundError):
            self.system.rent_vehicle("XX", "John", days=2)

    def test_rent_already_rented_vehicle_raises(self):
        self.system.rent_vehicle("C1", "John", days=2)
        with self.assertRaises(VehicleUnavailableError):
            self.system.rent_vehicle("C1", "Jane", days=1)

    def test_return_vehicle_makes_it_available_again(self):
        self.system.rent_vehicle("C1", "John", days=2)
        self.system.return_vehicle("C1")
        self.assertIn(self.car, self.system.list_available_vehicles())

    def test_rental_history_recorded(self):
        record = self.system.rent_vehicle("C1", "John", days=2)
        history = self.system.rental_history()
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0], record)
        self.assertEqual(record.total_cost, 2400.0)


if __name__ == "__main__":
    unittest.main()
