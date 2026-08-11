from agents.base_agent import run_agent

from models.response_models import BackendResponse

from prompts.backend_prompt import BACKEND_PROMPT


def generate_backend(project: str) -> BackendResponse:

    # =========================================
    # BUILD BACKEND PROMPT
    # =========================================

    prompt = BACKEND_PROMPT.format(
        project=project
    )

    # =========================================
    # RUN BACKEND AGENT
    # =========================================

    result = run_agent(
        prompt=prompt,
        response_model=BackendResponse
    )

    # =========================================
    # RETURN VALIDATED RESULT
    # =========================================

    return result


# if __name__ == "__main__":

#     test_project = """
#     Build an e-commerce platform where customers can browse products,
#     place orders, make payments, track shipments, and manage returns.
#     Sellers should be able to manage their products and orders.
#     """

#     print("\n========== BACKEND AGENT TEST ==========")

#     try:

#         result = generate_backend(
#             test_project
#         )

#         print("\n========== BACKEND OUTPUT ==========")

#         print(
#             result.model_dump_json(
#                 indent=2
#             )
#         )

#     except Exception as e:

#         print("\n========== BACKEND AGENT FAILED ==========")

#         print(
#             str(e)
#         )