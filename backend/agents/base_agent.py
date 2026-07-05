from llm.llm_manager import LLMManager
from parsers.json_parser import parse_json


# Create one manager
llm_manager = LLMManager()


def run_agent(prompt: str, response_model):

    # Step 1: Generate AI response
    response = llm_manager.generate(prompt)

    # Step 2: Parse JSON
    data = parse_json(response)

    # Step 3: Validate with Pydantic
    validated_response = response_model(**data)

    return validated_response