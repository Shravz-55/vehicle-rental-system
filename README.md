# Vehicle Rental System

A small Python OOP project simulating a vehicle rental company that manages
different types of vehicles (Cars, Bikes), each with their own attributes and
rental pricing rules.

## Design overview

```
Vehicle (abstract base class)
 ├── vehicle_number, brand, base_price_per_day, is_rented
 ├── calculate_rental(days)      -> abstract, overridden per vehicle type
 ├── vehicle_type()              -> abstract, overridden per vehicle type
 └── display_details()           -> shared formatting, extended by subclasses

Car(Vehicle)
 └── seats -> SUVs (>= 6 seats) get a per-day surcharge

Bike(Vehicle)
 └── engine_cc -> bikes over 350cc get a per-day surcharge;
                  rentals of 7+ days get a 10% discount

RentalRecord   -> a dataclass capturing one rental transaction (receipt)
RentalSystem   -> owns the fleet, handles renting/returning vehicles,
                  and keeps a rental history
```

### OOP concepts demonstrated
- **Abstraction** – `Vehicle` is an `ABC` with abstract methods
  (`calculate_rental`, `vehicle_type`) that every concrete vehicle must
  implement.
- **Inheritance** – `Car` and `Bike` inherit shared fields/behaviour
  (vehicle number, brand, price, rented status, display formatting) from
  `Vehicle`.
- **Encapsulation** – internal state is stored in "private" attributes
  (`_vehicle_number`, `_is_rented`, etc.) and exposed via read-only
  `@property` accessors.
- **Polymorphism** – `RentalSystem` and `main.py` work with a plain list of
  `Vehicle` objects; calling `.calculate_rental(days)` or
  `.display_details()` runs the correct type-specific logic without any
  `isinstance` checks.
- Custom exceptions (`VehicleNotFoundError`, `VehicleUnavailableError`,
  `VehicleAlreadyExistsError`) model real rental-business error cases
  instead of relying on generic exceptions.

## Project structure

```
vehicle-rental-system/
├── main.py                # Demo script - run this
├── src/
│   ├── vehicle.py         # Abstract base class
│   ├── car.py              # Car (adds seats, SUV surcharge)
│   ├── bike.py              # Bike (adds engine cc, high-cc surcharge, weekly discount)
│   ├── rental.py           # RentalRecord dataclass
│   ├── rental_system.py    # Fleet management / renting / returning
│   └── exceptions.py       # Custom exception types
└── tests/
    ├── test_vehicles.py       # Unit tests for rental calculations
    └── test_rental_system.py  # Unit tests for fleet/rental workflow
```

## Running the demo

Requires Python 3.8+, no external dependencies.

```bash
python3 main.py
```

This will:
1. Create a small fleet of Cars and Bikes.
2. Display the available fleet.
3. Rent several vehicles to different customers (showing surcharge and
   discount rules in action).
4. Attempt to rent an already-rented vehicle (shows error handling).
5. Return a vehicle and show it becomes available again.
6. Print the full rental history / receipts.

## Running the tests

```bash
python3 -m unittest discover -s tests
```

## Extending the system

Adding a new vehicle type (e.g. `Truck`) only requires creating a new
subclass of `Vehicle` that implements `calculate_rental()` and
`vehicle_type()`; no changes are needed in `RentalSystem` or `main.py`
thanks to polymorphism.
