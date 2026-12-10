class CarNotFoundError(Exception):

    def __init__(self, car_id: int):
        super().__init__(f"La voiture {car_id} n'existe pas.")