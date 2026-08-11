from prompts.api_prompt import API_PROMPT

from models.response_models import (
    ApiResponse,
    RequirementResponse,
    TechnologyResponse,
    ArchitectureResponse,
    DatabaseResponse,
)

from agents.base_agent import run_agent


def generate_api(
    project_idea: str,
    requirements: RequirementResponse,
    technology: TechnologyResponse,
    architecture: ArchitectureResponse,
    database: DatabaseResponse
) -> ApiResponse:

    # print("\n========== API AGENT INPUT ==========")

    # print("\nPROJECT:")
    # print(project_idea)

    # print("\nREQUIREMENTS RECEIVED:")
    # print(requirements.model_dump_json(indent=2))

    # print("\nTECHNOLOGY RECEIVED:")
    # print(technology.model_dump_json(indent=2))

    # print("\nARCHITECTURE RECEIVED:")
    # print(architecture.model_dump_json(indent=2))

    # print("\nDATABASE RECEIVED:")
    # print(database.model_dump_json(indent=2))

    

    prompt = API_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json(),
        technology=technology.model_dump_json(),
        architecture=architecture.model_dump_json(),
        database=database.model_dump_json()
    )

    # return run_agent(
    #     prompt=prompt,
    #     response_model=ApiResponse
    # )

    # print("\n========== API PROMPT ==========")
    # print(prompt)

    result = run_agent(
        prompt=prompt,
        response_model=ApiResponse
    )

    # print("\n========== API OUTPUT ==========")
    # print(result.model_dump_json(indent=2))

    return result