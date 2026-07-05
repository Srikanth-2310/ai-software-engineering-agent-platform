from pydantic import BaseModel

class ProjectRequest(BaseModel):
    idea: str