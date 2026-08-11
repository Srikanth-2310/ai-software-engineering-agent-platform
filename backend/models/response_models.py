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

class DatabaseResponse(BaseModel):
    database_name: str
    tables: list[str]
    primary_keys: list[str]
    foreign_keys: list[str]
    relationships: list[str]
    indexes: list[str]


class UIPage(BaseModel):
    page_name: str
    purpose: str
    components: list[str]


class UiResponse(BaseModel):
    design_style: str
    navigation: list[str]
    pages: list[UIPage]


class ApiEndpoint(BaseModel):
    module: str
    method: str
    endpoint: str
    description: str


class ApiResponse(BaseModel):
    base_url: str
    apis: list[ApiEndpoint]



class FrontendResponse(BaseModel):
    framework: str
    routing: str
    state_management: str
    styling: list[str]
    folder_structure: list[str]
    libraries: list[str]
    best_practices: list[str]


class BackendResponse(BaseModel):
    framework: str
    architecture_pattern: str
    authentication: str
    database_orm: str
    folders: list[str]
    middleware: list[str]
    best_practices: list[str]


class TestingResponse(BaseModel):
    testing_types: list[str]
    testing_tools: list[str]
    test_cases: list[str]
    automation_tools: list[str]
    best_practices: list[str]

class SecurityResponse(BaseModel):
    authentication: list[str]
    authorization: list[str]
    security_measures: list[str]
    security_tools: list[str]
    best_practices: list[str]


class DevOpsResponse(BaseModel):
    containerization: list[str]
    orchestration: list[str]
    ci_cd: list[str]
    cloud_platform: list[str]
    monitoring: list[str]
    best_practices: list[str]