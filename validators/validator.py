from dataclasses import dataclass
from datetime import datetime

class ValidationError(Exception):
    def __init__(self, message, field):
        super().__init__(message)
        self.field = field
        
class InvalidSpeedError(ValidationError):
    def __init__(self, message='Speed out of bounds', field='speed'):
        super().__init__(message, field)

class InvalidPositionError(ValidationError):
    def __init__(self, message='Position out of bounds', field='position'):
        super().__init__(message, field)

class DuplicateVehicleError(ValidationError):
    def __init__(self, message='Duplicated Vehicle ID', field='id'):
        super().__init__(message, field)


@dataclass
class Vehicle:
    speed: int
    position: tuple[int,int]
    id: int
    plate: str
    timestamp: datetime

class VehicleValidator:
    def __init__(self):
        self._seen_ids = set()

    def validate(self, vehicle:Vehicle): 

        #check for values out of bounds
        if (vehicle.speed < 0) or vehicle.speed > 150:
            raise InvalidSpeedError()
        
        if (vehicle.position[0] > 19.8 or vehicle.position[0] < 19.0) or (vehicle.position[1] < -99.4 or vehicle.position[1] > -98.9):
            raise InvalidPositionError()

       #check for ids duplicated 
        if vehicle.id in self._seen_ids:
            raise DuplicateVehicleError()
        else:
            self._seen_ids.add(vehicle.id)

        return

    def reset(self):
        self._seen_ids = set()
        
        

