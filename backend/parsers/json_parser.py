import json
import re
from json import JSONDecodeError


def parse_json(response: str):

    # Remove leading/trailing spaces
    response = response.strip()

    # Remove ```json ... ```
    response = re.sub(r"^```json", "", response, flags=re.IGNORECASE)
    response = re.sub(r"^```", "", response)
    response = re.sub(r"```$", "", response)

    response = response.strip()

    try:
        return json.loads(response)

    except JSONDecodeError as e:

        print("\n========== RAW AI RESPONSE ==========")
        print(response)
        print("=====================================\n")

        raise ValueError(
            f"Invalid JSON received from LLM.\n\n{e}"
        )