class RentalSystemError(Exception):
    """Base class for all rental system errors."""


class VehicleNotFoundError(RentalSystemError):
    """Raised when a vehicle number does not exist in the fleet."""


class VehicleUnavailableError(RentalSystemError):
    """Raised when trying to rent a vehicle that is already rented."""


class VehicleAlreadyExistsError(RentalSystemError):
    """Raised when adding a vehicle whose number is already registered."""
