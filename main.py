"""Demo script for the Vehicle Rental System.

Run with:  python3 main.py
"""

from src.bike import Bike
from src.car import Car
from src.exceptions import RentalSystemError
from src.rental_system import RentalSystem


def print_header(title: str) -> None:
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def main() -> None:
    system = RentalSystem()

    # Create a mix of vehicle types - demonstrates polymorphism, since
    # RentalSystem and this script only ever talk to the common Vehicle
    # interface, regardless of the concrete type.
    fleet = [
        Car("KA01AB1234", "Maruti Swift", 1200.0, seats=5),
        Car("KA01CD5678", "Toyota Innova", 2500.0, seats=7),        # SUV surcharge applies
        Bike("KA02EF4321", "Honda Activa", 400.0, engine_cc=110),
        Bike("KA02GH8765", "Royal Enfield Interceptor", 900.0, engine_cc=650),  # high-cc surcharge
    ]
    for vehicle in fleet:
        system.add_vehicle(vehicle)

    print_header("Available Fleet")
    for vehicle in system.list_available_vehicles():
        print(vehicle.display_details())

    print_header("Renting Vehicles")
    try:
        print(system.rent_vehicle("KA01AB1234", "Asha Rao", days=3).receipt())
        print(system.rent_vehicle("KA01CD5678", "Vikram Shah", days=10).receipt())
        print(system.rent_vehicle("KA02EF4321", "Priya Nair", days=2).receipt())
        print(system.rent_vehicle("KA02GH8765", "Rahul Mehta", days=7).receipt())
    except RentalSystemError as error:
        print(f"Error: {error}")

    print_header("Fleet Status After Renting")
    for vehicle in system.list_all_vehicles():
        print(vehicle.display_details())

    print_header("Attempting to Rent an Already-Rented Vehicle")
    try:
        system.rent_vehicle("KA01AB1234", "Someone Else", days=1)
    except RentalSystemError as error:
        print(f"Error: {error}")

    print_header("Returning a Vehicle")
    system.return_vehicle("KA01AB1234")
    print("KA01AB1234 has been returned.\n")
    for vehicle in system.list_available_vehicles():
        print(vehicle.display_details())

    print_header("Rental History")
    for record in system.rental_history():
        print(record.receipt())


if __name__ == "__main__":
    main()
