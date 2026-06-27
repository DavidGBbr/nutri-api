from typing import Annotated

from fastapi import Depends, APIRouter, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import EmailAlreadyExistsError
from app.repositories.nutritionist_repository import NutritionistRepository
from app.schemas.v1.nutritionist import NutritionistCreate, NutritionistResponse
from app.services.nutritionist_service import NutritionistService
from app.dtos.nutritionist_dto import CreateNutritionistDTO

router = APIRouter(prefix="/nutritionists", tags=["Nutritionists"])
SessionDep = Annotated[Session, Depends(get_db)]


@router.post(
    "/", response_model=NutritionistResponse, status_code=status.HTTP_201_CREATED
)
def create_nutritionist(data: NutritionistCreate, db: SessionDep):
    repository = NutritionistRepository(db)
    service = NutritionistService(db_session=db, repository=repository)
    dto = CreateNutritionistDTO(
        name=data.name,
        email=str(data.email),
        password=data.password,
        phone=data.phone,
        crn=data.crn,
    )

    try:
        return service.create(dto)
    except EmailAlreadyExistsError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="Email already exists"
        )
