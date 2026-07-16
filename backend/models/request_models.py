from pydantic import BaseModel, Field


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