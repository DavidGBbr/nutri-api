from dataclasses import dataclass


@dataclass
class CreateNutritionistDTO:
    name: str
    email: str
    password: str
    phone: str | None = None
    crn: str | None = None
