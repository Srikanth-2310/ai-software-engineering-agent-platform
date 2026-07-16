from pydantic import BaseModel, Field, EmailStr


# =========================================================
# CREATE PROJECT SESSION REQUEST
# Used when starting a new project workspace
# =========================================================

class ProjectRequest(BaseModel):
    idea: str = Field(
        ...,
        min_length=1
    )


# =========================================================
# ANALYZE PROJECT REQUEST
# Used when running AI agents inside an existing session
# =========================================================

class AnalyzeProjectRequest(BaseModel):
    idea: str = Field(
        ...,
        min_length=1
    )

    session_id: str = Field(
        ...,
        min_length=1
    )

# =========================================================
# USER REGISTRATION REQUEST
# =========================================================

class RegisterRequest(BaseModel):
    username: str = Field(
        ...,
        min_length=3,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        ...,
        min_length=8
    )


# =========================================================
# USER LOGIN REQUEST
# =========================================================

class LoginRequest(BaseModel):
    email: EmailStr

    password: str = Field(
        ...,
        min_length=8
    )