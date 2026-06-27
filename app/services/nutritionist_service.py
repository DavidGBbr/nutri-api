from app.dtos.nutritionist_dto import CreateNutritionistDTO
from app.models.nutritionist import Nutritionist
from app.exceptions import EmailAlreadyExistsError
from pwdlib import PasswordHash
from app.repositories.nutritionist_repository import NutritionistRepository
from sqlalchemy.orm import Session


class NutritionistService:
    def __init__(
        self,
        repository: NutritionistRepository,
        db_session: Session,
        password_hasher=None,
    ):
        self.repository = repository
        self.db = db_session
        self.password_hasher = password_hasher or PasswordHash.recommended()

    def hash_password(self, password: str) -> str:
        return self.password_hasher.hash(password)

    def create(self, data: CreateNutritionistDTO) -> Nutritionist:
        email_exists = self.repository.get_by_email(data.email)

        if email_exists:
            raise EmailAlreadyExistsError()

        password_hash = self.hash_password(data.password)

        try:
            nutritionist = self.repository.create(
                name=data.name,
                email=data.email,
                password_hash=password_hash,
                phone=data.phone,
                crn=data.crn,
            )
            self.db.commit()
            self.db.refresh(nutritionist)
            return nutritionist
        except Exception:
            self.db.rollback()
            raise
