from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate


class UserAlreadyExistsError(Exception):
    pass


class UserService:

    @staticmethod
    async def create_user(
        session: AsyncSession,
        data: UserCreate,
    ) -> User:

        existing_user = await UserRepository.get_by_email(
            session=session,
            email=data.email,
        )

        if existing_user is not None:
            raise UserAlreadyExistsError(
                f"User with email {data.email} already exists"
            )

        user = User(
            email=data.email,
            display_name=data.display_name,
        )

        try:
            user = await UserRepository.create(
                session=session,
                user=user,
            )

            await session.commit()

            return user

        except IntegrityError:
            await session.rollback()

            raise UserAlreadyExistsError(
                f"User with email {data.email} already exists"
            )


    @staticmethod
    async def get_user(
        session: AsyncSession,
        user_id: int,
    ) -> User | None:

        return await UserRepository.get_by_id(
            session=session,
            user_id=user_id,
        )