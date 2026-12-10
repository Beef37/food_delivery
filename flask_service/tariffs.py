from abc import ABC, abstractmethod
from decimal import Decimal

class Delivery(ABC):
    @abstractmethod
    def calculate_price(self, distance):
        pass

class WalkingDelivery(Delivery):
    def calculate_price(self, distance):
        return Decimal('150')

class CarDelivery(Delivery):
    def calculate_price(self, distance):
        return Decimal('100') + distance * Decimal('30')

class ExpressDelivery(Delivery):
    def calculate_price(self, distance):
        return CarDelivery().calculate_price(distance) * Decimal('1.5')

TARIFFS = {'walking': WalkingDelivery, 'car': CarDelivery, 'express': ExpressDelivery}
