import json
from json import JSONDecodeError

def parse_json(response: str):

    try:

        return json.loads(response)

    except JSONDecodeError as e:

        raise ValueError(
            f"Invalid JSON received from Gemini.\n\n{e}"
        )