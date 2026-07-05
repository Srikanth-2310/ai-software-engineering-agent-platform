from agents.base_agent import run_agent
from models.response_models import RequirementResponse
from prompts.requirement_prompt import REQUIREMENT_PROMPT


def analyze_requirement(project_idea: str):

    prompt = REQUIREMENT_PROMPT.format(
        project=project_idea
    )

    return run_agent(
        prompt=prompt,
        response_model=RequirementResponse
    )































# from services.gemini_service import ask_gemini
# from models.response_models import RequirementResponse
# from prompts.requirement_prompt import REQUIREMENT_PROMPT


# def analyze_requirement(project_idea):

#     try:

#         prompt = REQUIREMENT_PROMPT.format(
#             project=project_idea
#         )

#         # prompt = f"""
#         # Analyze the project:

#         # {project_idea}

#         # Generate major modules.
#         # """

#         # result = ask_gemini(prompt)

#         # return RequirementResponse(
#         #         project_name=project_idea,
#         #         ai_analysis=result
#         # )

#     except Exception as e:

#         error_msg = str(e)

#     if "429" in error_msg:
#         return {
#             "project_name": project_idea,
#             "error": "Gemini quota exceeded. Please try again in a minute."
#         }
#     return RequirementResponse(
#         project_name=project_idea,
#         ai_analysis="""
#         User Management
#         Authentication
#         Dashboard
#         Reports
#         """
#     )

