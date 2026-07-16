from sqlalchemy.orm import Session

from authentication.hashing import (
    hash_password,
    verify_password,
)

from database.tables import User


# =========================================================
# GET USER BY EMAIL
# =========================================================

def get_user_by_email(
    db: Session,
    email: str
) -> User | None:

    return (
        db.query(User)
        .filter(User.email == email)
        .first()
    )


# =========================================================
# GET USER BY USERNAME
# =========================================================

def get_user_by_username(
    db: Session,
    username: str
) -> User | None:

    return (
        db.query(User)
        .filter(User.username == username)
        .first()
    )


# =========================================================
# CREATE NEW USER
# =========================================================

def create_user(
    db: Session,
    username: str,
    email: str,
    password: str
) -> User:

    hashed_password = hash_password(password)

    user = User(
        username=username,
        email=email,
        hashed_password=hashed_password
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


# =========================================================
# AUTHENTICATE USER
# =========================================================

def authenticate_user(
    db: Session,
    email: str,
    password: str
) -> User | None:

    user = get_user_by_email(
        db=db,
        email=email
    )

    if user is None:
        return None

    if not verify_password(
        password,
        user.hashed_password
    ):
        return None

    return user