from fastapi import APIRouter, Depends, status

from cars.schemas import CarCreate, CarUpdate, CarResponse
from cars.repository import CarRepository
from cars.service import CarService


router = APIRouter(
    prefix="/api/cars",
    tags=["Cars"]
)


def get_car_service():
    return CarService(CarRepository())


@router.get("", response_model=list[CarResponse])
def get_cars(
    service: CarService = Depends(get_car_service)
):
    return service.get_all()


@router.get("/{car_id}", response_model=CarResponse)
def get_car(
    car_id: int,
    service: CarService = Depends(get_car_service)
):
    return service.get_by_id(car_id)


@router.post(
    "",
    response_model=CarResponse,
    status_code=status.HTTP_201_CREATED
)
def create_car(
    data: CarCreate,
    service: CarService = Depends(get_car_service)
):
    return service.create(data)


@router.put("/{car_id}", response_model=CarResponse)
def update_car(
    car_id: int,
    data: CarUpdate,
    service: CarService = Depends(get_car_service)
):
    return service.update(car_id, data)


@router.delete(
    "/{car_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_car(
    car_id: int,
    service: CarService = Depends(get_car_service)
):
    service.delete(car_id)