from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import (
    HTTPAuthorizationCredentials,
    HTTPBearer,
)
from sqlalchemy.orm import Session

from authentication.auth_service import (
    authenticate_user,
    create_user,
    get_user_by_email,
    get_user_by_username,
)
from authentication.jwt_handler import (
    create_access_token,
    verify_access_token,
)
from database.connection import get_db
from models.request_models import (
    LoginRequest,
    RegisterRequest,
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

# JWT Authentication Scheme
security = HTTPBearer()


# =========================================================
# GET CURRENT LOGGED-IN USER
# =========================================================

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(
        security
    ),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    payload = verify_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    email = payload.get("sub")

    user = get_user_by_email(
        db=db,
        email=email
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


# =========================================================
# REGISTER
# =========================================================

@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):

    if get_user_by_email(db, request.email):
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    if get_user_by_username(db, request.username):
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    user = create_user(
        db=db,
        username=request.username,
        email=request.email,
        password=request.password
    )

    return {
        "message": "User registered successfully",
        "user_id": user.id,
        "username": user.username,
        "email": user.email
    }


# =========================================================
# LOGIN
# =========================================================

@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    user = authenticate_user(
        db=db,
        email=request.email,
        password=request.password
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        {
            "sub": user.email
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "username": user.username
    }

# =========================================================
# CURRENT USER
# =========================================================

@router.get("/me")
def current_user(
    user=Depends(get_current_user)
):

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "is_active": user.is_active
    }