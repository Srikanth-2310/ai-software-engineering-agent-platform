from typing import Optional

from models.response_models import (
    RequirementResponse,
    TechnologyResponse,
    ArchitectureResponse,
    DatabaseResponse,
    ApiResponse,
    UIResponse,
    FrontendResponse,
    BackendResponse,
    TestingResponse,
    SecurityResponse,
    DevOpsResponse,
)


class AgentContext:

    def __init__(self, project_idea: str):

        self.project_idea = project_idea

        # Agent outputs
        self.requirements: Optional[RequirementResponse] = None
        self.technology: Optional[TechnologyResponse] = None
        self.architecture: Optional[ArchitectureResponse] = None

        self.database: Optional[DatabaseResponse] = None
        self.api: Optional[ApiResponse] = None
        self.ui: Optional[UIResponse] = None

        self.frontend: Optional[FrontendResponse] = None
        self.backend: Optional[BackendResponse] = None

        self.testing: Optional[TestingResponse] = None
        self.security: Optional[SecurityResponse] = None
        self.devops: Optional[DevOpsResponse] = None