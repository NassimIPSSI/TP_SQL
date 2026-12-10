from decimal import Decimal
from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class CarBase(BaseModel):
    brand: str = Field(min_length=1, max_length=100)
    model: str = Field(min_length=1, max_length=100)
    year: int = Field(ge=1886, le=date.today().year + 1)
    color: str = Field(min_length=1, max_length=50)
    price: Decimal = Field(
        ge=0,
        max_digits=10,
        decimal_places=2
    )
    mileage: int = Field(ge=0)


class CarCreate(CarBase):
    pass


class CarUpdate(CarBase):
    pass


class CarResponse(CarBase):
    id: int

    model_config = ConfigDict(from_attributes=True)