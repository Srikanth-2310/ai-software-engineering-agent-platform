import json
import re
from json import JSONDecodeError


def parse_json(response: str):

    response = response.strip()

    # Remove markdown fences
    response = re.sub(r"^```json", "", response, flags=re.IGNORECASE)
    response = re.sub(r"^```", "", response)
    response = re.sub(r"```$", "", response)

    response = response.strip()

    # Extract only JSON
    start = response.find("{")
    end = response.rfind("}")

    if start != -1 and end != -1:
        response = response[start:end + 1]

    try:
        return json.loads(response)

    except JSONDecodeError as e:
        print("\n========== RAW AI RESPONSE ==========")
        print(response)
        print("=====================================\n")

        raise ValueError(
            f"Invalid JSON received from LLM.\n\n{e}"
        )