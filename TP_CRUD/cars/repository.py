from cars.models import Car


class CarRepository:

    def get_all(self):
        return list(Car.objects.all())

    def get_by_id(self, car_id: int):
        return Car.objects.filter(id=car_id).first()

    def create(self, data: dict):
        return Car.objects.create(**data)

    def update(self, car: Car, data: dict):
        for key, value in data.items():
            setattr(car, key, value)

        car.save()
        return car

    def delete(self, car: Car):
        car.delete()