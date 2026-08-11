from agents.base_agent import run_agent

from models.response_models import (
    ArchitectureResponse,
    RequirementResponse,
    TechnologyResponse,
)

from prompts.architecture_prompt import ARCHITECTURE_PROMPT


def generate_architecture(
    project_idea: str,
    requirements: RequirementResponse,
    technology: TechnologyResponse
):

    # print("\n========== ARCHITECTURE AGENT INPUT ==========")

    # print("\nPROJECT:")
    # print(project_idea)

    # print("\nREQUIREMENTS RECEIVED:")
    # print(requirements.model_dump_json(indent=2))

    # print("\nTECHNOLOGY RECEIVED:")
    # print(technology.model_dump_json(indent=2))

    prompt = ARCHITECTURE_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json(),
        technology=technology.model_dump_json()
    )

    # print("\n========== ARCHITECTURE PROMPT ==========")
    # print(prompt)

    return run_agent(
        prompt=prompt,
        response_model=ArchitectureResponse
    )

    