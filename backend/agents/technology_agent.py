from agents.base_agent import run_agent
from models.response_models import TechnologyResponse
from prompts.technology_prompt import TECHNOLOGY_PROMPT


def recommend_technology(project_idea: str):

    prompt = TECHNOLOGY_PROMPT.format(
        project=project_idea
    )

    return run_agent(
        prompt=prompt,
        response_model=TechnologyResponse
    )