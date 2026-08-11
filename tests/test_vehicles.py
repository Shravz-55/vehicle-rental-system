import unittest

from src.bike import Bike
from src.car import Car


class TestCar(unittest.TestCase):
    def test_regular_car_no_surcharge(self):
        car = Car("C1", "Honda City", 1000.0, seats=5)
        self.assertEqual(car.calculate_rental(3), 3000.0)

    def test_suv_surcharge_applied(self):
        car = Car("C2", "Toyota Innova", 2000.0, seats=7)
        # base: 2000 * 2 = 4000, surcharge: 300 * 2 = 600
        self.assertEqual(car.calculate_rental(2), 4600.0)

    def test_invalid_days_raises(self):
        car = Car("C3", "Hyundai i20", 900.0, seats=5)
        with self.assertRaises(ValueError):
            car.calculate_rental(0)

    def test_invalid_seats_raises(self):
        with self.assertRaises(ValueError):
            Car("C4", "Bad Car", 900.0, seats=0)


class TestBike(unittest.TestCase):
    def test_regular_bike(self):
        bike = Bike("B1", "Honda Activa", 400.0, engine_cc=110)
        self.assertEqual(bike.calculate_rental(3), 1200.0)

    def test_high_cc_surcharge(self):
        bike = Bike("B2", "Kawasaki Ninja", 1500.0, engine_cc=650)
        # base: 1500 * 2 = 3000, surcharge: 150 * 2 = 300, days < 7 so no discount
        self.assertEqual(bike.calculate_rental(2), 3300.0)

    def test_weekly_discount(self):
        bike = Bike("B3", "Honda Activa", 400.0, engine_cc=110)
        # base: 400 * 7 = 2800, no surcharge, 10% discount => 2520
        self.assertEqual(bike.calculate_rental(7), 2520.0)

    def test_high_cc_and_weekly_discount_combined(self):
        bike = Bike("B4", "Kawasaki Ninja", 1500.0, engine_cc=650)
        # base: 1500*7=10500, surcharge: 150*7=1050 => 11550, then 10% off => 10395
        self.assertEqual(bike.calculate_rental(7), 10395.0)


if __name__ == "__main__":
    unittest.main()
