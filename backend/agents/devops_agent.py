from prompts.devops_prompt import DEVOPS_PROMPT

from models.response_models import DevOpsResponse

from agents.base_agent import run_agent


def generate_devops(
    project_idea: str
) -> DevOpsResponse:

    # =========================================
    # BUILD DEVOPS PROMPT
    # =========================================

    prompt = DEVOPS_PROMPT.format(
        project=project_idea
    )

    # =========================================
    # RUN DEVOPS AGENT
    # =========================================

    result = run_agent(
        prompt=prompt,
        response_model=DevOpsResponse
    )

    # =========================================
    # DEBUG OUTPUT
    # =========================================

    # print(
    #     "\n========== DEVOPS OUTPUT =========="
    # )

    # print(
    #     result.model_dump_json(
    #         indent=2
    #     )
    # )

    return result


# if __name__ == "__main__":

#     test_project = """
#     Build an e-commerce platform where customers can browse products,
#     create accounts, place orders, make payments, track shipments,
#     and request returns. Sellers can manage products and orders.
#     """

#     print(
#         "\n========== DEVOPS AGENT TEST =========="
#     )

#     try:

#         result = generate_devops(
#             test_project
#         )

#         print(
#             "\n========== DEVOPS TEST PASSED =========="
#         )

#         print(
#             result.model_dump_json(
#                 indent=2
#             )
#         )

#     except Exception as e:

#         print(
#             "\n========== DEVOPS AGENT TEST FAILED =========="
#         )

#         print(
#             str(e)
#         )