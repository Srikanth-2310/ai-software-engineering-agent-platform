from prompts.testing_prompt import TESTING_PROMPT

from models.response_models import TestingResponse

from agents.base_agent import run_agent


def generate_testing(
    project_idea: str
) -> TestingResponse:

    # =========================================
    # BUILD TESTING PROMPT
    # =========================================

    prompt = TESTING_PROMPT.format(
        project=project_idea
    )

    # =========================================
    # RUN TESTING AGENT
    # =========================================

    result = run_agent(
        prompt=prompt,
        response_model=TestingResponse
    )

    # =========================================
    # RETURN VALIDATED RESULT
    # =========================================

    return result


# if __name__ == "__main__":

#     test_project = """
#     Build an e-commerce platform where customers can browse products,
#     add products to a cart, place orders, make payments, track shipments,
#     and request returns.
#     """

#     print("\n========== TESTING AGENT TEST ==========")

#     try:

#         result = generate_testing(
#             test_project
#         )

#         print("\n========== TESTING OUTPUT ==========")

#         print(
#             result.model_dump_json(
#                 indent=2
#             )
#         )

#     except Exception as e:

#         print(
#             "\n========== TESTING AGENT FAILED =========="
#         )

#         print(
#             str(e)
#         )