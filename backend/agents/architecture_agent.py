from agents.base_agent import run_agent
from models.response_models import ArchitectureResponse
from prompts.architecture_prompt import ARCHITECTURE_PROMPT


def generate_architecture(project_idea: str):

    prompt = ARCHITECTURE_PROMPT.format(
        project=project_idea
    )

    return run_agent(
        prompt=prompt,
        response_model=ArchitectureResponse
    )