from agents.base_agent import run_agent

from models.response_models import (
    TechnologyResponse,
    RequirementResponse,
)

from prompts.technology_prompt import TECHNOLOGY_PROMPT


def recommend_technology(
    project_idea: str,
    requirements: RequirementResponse
):

    prompt = TECHNOLOGY_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json()
    )

    return run_agent(
        prompt=prompt,
        response_model=TechnologyResponse
    )
