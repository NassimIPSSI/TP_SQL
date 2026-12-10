from cars.repository import CarRepository
from cars.schemas import CarCreate, CarUpdate
from cars.exceptions import CarNotFoundError


class CarService:

    def __init__(self, repository: CarRepository):
        self.repository = repository

    def get_all(self):
        return self.repository.get_all()

    def get_by_id(self, car_id: int):
        car = self.repository.get_by_id(car_id)

        if car is None:
            raise CarNotFoundError(car_id)

        return car

    def create(self, data: CarCreate):
        return self.repository.create(data.model_dump())

    def update(self, car_id: int, data: CarUpdate):
        car = self.get_by_id(car_id)

        return self.repository.update(
            car,
            data.model_dump()
        )

    def delete(self, car_id: int):
        car = self.get_by_id(car_id)

        self.repository.delete(car)