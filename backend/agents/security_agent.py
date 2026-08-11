from agents.base_agent import run_agent

from prompts.security_prompt import SECURITY_PROMPT

from models.response_models import (
    SecurityResponse,
    RequirementResponse,
    TechnologyResponse,
    ArchitectureResponse,
    DatabaseResponse,
    ApiResponse,
    UiResponse,
)


def generate_security(
    project_idea: str,
    requirements: RequirementResponse,
    technology: TechnologyResponse,
    architecture: ArchitectureResponse,
    database: DatabaseResponse,
    api: ApiResponse,
    ui: UiResponse
) -> SecurityResponse:

    # =========================================
    # BUILD SECURITY PROMPT
    # =========================================

    prompt = SECURITY_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json(),
        technology=technology.model_dump_json(),
        architecture=architecture.model_dump_json(),
        database=database.model_dump_json(),
        api=api.model_dump_json(),
        ui=ui.model_dump_json()
    )

    # =========================================
    # RUN SECURITY AGENT
    # =========================================

    result = run_agent(
        prompt=prompt,
        response_model=SecurityResponse
    )

    # =========================================
    # DEBUG OUTPUT
    # =========================================

    # print(
    #     "\n========== SECURITY OUTPUT =========="
    # )

    # print(
    #     result.model_dump_json(
    #         indent=2
    #     )
    # )

    return result


# if __name__ == "__main__":

#     from models.response_models import (
#         RequirementResponse,
#         TechnologyResponse,
#         ArchitectureResponse,
#         DatabaseResponse,
#         ApiResponse,
#         UiResponse,
#     )

#     test_project = """
#     Build an e-commerce platform where customers can browse products,
#     create accounts, place orders, make payments, track shipments,
#     and request returns. Sellers can manage products and orders.
#     """

#     requirements = RequirementResponse(
#         project_name="E-Commerce Platform",
#         actors=[
#             "Customer",
#             "Seller",
#             "Administrator"
#         ],
#         modules=[
#             "Authentication",
#             "Product Management",
#             "Order Management",
#             "Payment",
#             "Shipment Tracking"
#         ],
#         functional_requirements=[
#             "Users can register and log in",
#             "Customers can place orders",
#             "Sellers can manage products",
#             "Customers can track shipments"
#         ],
#         non_functional_requirements=[
#             "The system must be secure",
#             "The system must be scalable"
#         ]
#     )

#     technology = TechnologyResponse(
#         frontend=[
#             "React"
#         ],
#         backend=[
#             "FastAPI"
#         ],
#         database=[
#             "PostgreSQL"
#         ],
#         tools=[
#             "Git",
#             "Docker"
#         ],
#         deployment=[
#             "Cloud deployment"
#         ]
#     )

#     architecture = ArchitectureResponse(
#         architecture_style="Layered Architecture",
#         frontend_layer=[
#             "React frontend"
#         ],
#         backend_layer=[
#             "FastAPI backend"
#         ],
#         database_layer=[
#             "PostgreSQL database"
#         ],
#         ai_layer=[],
#         deployment_layer=[
#             "Docker"
#         ]
#     )

#     database = DatabaseResponse(
#         database_name="ecommerce_database",
#         tables=[
#             "users",
#             "products",
#             "orders"
#         ],
#         primary_keys=[
#             "users.user_id",
#             "products.product_id",
#             "orders.order_id"
#         ],
#         foreign_keys=[
#             "orders.user_id -> users.user_id"
#         ],
#         relationships=[],
#         indexes=[]
#     )

#     api = ApiResponse(
#         base_url="/api",
#         apis=[]
#     )

#     ui = UiResponse(
#         design_style="Responsive",
#         navigation=[
#             "Home",
#             "Products",
#             "Orders"
#         ],
#         pages=[]
#     )

#     print(
#         "\n========== SECURITY AGENT TEST =========="
#     )

#     try:

#         result = generate_security(
#             test_project,
#             requirements,
#             technology,
#             architecture,
#             database,
#             api,
#             ui
#         )

#         print(
#             "\n========== SECURITY TEST PASSED =========="
#         )

#         print(
#             result.model_dump_json(
#                 indent=2
#             )
#         )

#     except Exception as e:

#         print(
#             "\n========== SECURITY AGENT TEST FAILED =========="
#         )

#         print(
#             str(e)
#         )