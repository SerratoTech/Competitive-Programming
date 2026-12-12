from collections import Counter


class ParkingSystem:
    def __init__(self, big: int, medium: int, small: int):
        self.__c = Counter({1: big, 2: medium, 3: small})

    def addCar(self, carType: int) -> bool:
        if self.__c[carType] > 0:
            self.__c[carType] -= 1
            return True
        return False


# Your ParkingSystem object will be instantiated and called as such:
# obj = ParkingSystem(big, medium, small)
# param_1 = obj.addCar(carType)
