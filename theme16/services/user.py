from exceptions import ConflictError


class UserService:
    def _validate_email(self, email: str):
        pass

    def _validate_user_exist(self, email:str):
        from app import db, User

        old_db_user = db.session.execute(db.select(User).where(
            User.email == email
        )).scalar()

        if old_db_user is not None:
            return ConflictError("User with this email already exists")


    def get_all(self, filters=None, order_by=None) -> list[dict]:
        from app import db, User

        return db.session.execute(db.select(User)).scalars().all()

    # def create(self, user: UserDTO) -> "User":
    def create(self, name:str, email, country_code, clean_phone) -> "User":
        from app import db, User

        # self._validate_email(UserDTO.email)
        self._validate_email(email)
        self._validate_user_exist(email)

        db_user = User(name=name, email=email, country_code=country_code, clean_phone=clean_phone)
        db.session.add(db_user)
        db.session.commit()

        return db_user