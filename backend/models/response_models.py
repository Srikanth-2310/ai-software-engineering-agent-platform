from pydantic import BaseModel
from typing import List


class RequirementResponse(BaseModel):
    project_name: str
    actors: List[str]
    modules: List[str]
    functional_requirements: List[str]
    non_functional_requirements: List[str]


class TechnologyResponse(BaseModel):
    frontend: List[str]
    backend: List[str]
    database: List[str]
    tools: List[str]
    deployment: List[str]


class ArchitectureResponse(BaseModel):
    architecture_style: str
    frontend_layer: List[str]
    backend_layer: List[str]
    database_layer: List[str]
    ai_layer: List[str]
    deployment_layer: List[str]
