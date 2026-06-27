from app.models.nutritionist import Nutritionist
from sqlalchemy.orm import Session


class NutritionistRepository:
    def __init__(self, db_session: Session):
        self.db = db_session

    def get_by_email(self, email: str) -> Nutritionist | None:
        return self.db.query(Nutritionist).filter(Nutritionist.email == email).first()

    def create(
        self,
        name: str,
        email: str,
        password_hash: str,
        phone: str | None,
        crn: str | None,
    ) -> Nutritionist:
        nutritionist = Nutritionist(
            name=name, email=email, password_hash=password_hash, phone=phone, crn=crn
        )
        self.db.add(nutritionist)
        return nutritionist
