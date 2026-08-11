from agents.base_agent import run_agent

from models.response_models import (
    FrontendResponse,
    RequirementResponse,
    TechnologyResponse,
    ArchitectureResponse,
    ApiResponse,
    UiResponse,
)

from prompts.frontend_prompt import FRONTEND_PROMPT


def generate_frontend(
    project_idea: str,
    requirements: RequirementResponse,
    technology: TechnologyResponse,
    architecture: ArchitectureResponse,
    api: ApiResponse,
    ui: UiResponse
) -> FrontendResponse:

    # =========================================
    # FRONTEND AGENT INPUT
    # =========================================

    # print("\n========== FRONTEND AGENT INPUT ==========")

    # print("\nPROJECT:")
    # print(project_idea)

    # print("\nREQUIREMENTS RECEIVED:")
    # print(requirements.model_dump_json(indent=2))

    # print("\nTECHNOLOGY RECEIVED:")
    # print(technology.model_dump_json(indent=2))

    # print("\nARCHITECTURE RECEIVED:")
    # print(architecture.model_dump_json(indent=2))

    # print("\nAPI RECEIVED:")
    # print(api.model_dump_json(indent=2))

    # print("\nUI RECEIVED:")
    # print(ui.model_dump_json(indent=2))

    # =========================================
    # BUILD PROMPT
    # =========================================

    prompt = FRONTEND_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json(),
        technology=technology.model_dump_json(),
        architecture=architecture.model_dump_json(),
        api=api.model_dump_json(),
        ui=ui.model_dump_json()
    )

    # =========================================
    # GENERATE FRONTEND ARCHITECTURE
    # =========================================

    result = run_agent(
        prompt=prompt,
        response_model=FrontendResponse
    )

    # =========================================
    # FRONTEND OUTPUT
    # =========================================

    # print("\n========== FRONTEND OUTPUT ==========")

    # print(
    #     result.model_dump_json(indent=2)
    # )

    return result