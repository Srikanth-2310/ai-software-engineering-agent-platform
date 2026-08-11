from agents.base_agent import run_agent

from prompts.ui_prompt import UI_PROMPT

from models.response_models import (
    UiResponse,
    RequirementResponse,
    TechnologyResponse,
    ArchitectureResponse,
    ApiResponse,
)


MAX_UI_ATTEMPTS = 3


def generate_ui(
    project_idea: str,
    requirements: RequirementResponse,
    technology: TechnologyResponse,
    architecture: ArchitectureResponse,
    api: ApiResponse
) -> UiResponse:

    # =========================================
    # INITIAL UI PROMPT
    # =========================================

    prompt = UI_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json(),
        technology=technology.model_dump_json(),
        architecture=architecture.model_dump_json(),
        api=api.model_dump_json()
    )

    # =========================================
    # UI GENERATION LOOP
    # =========================================

    for attempt in range(1, MAX_UI_ATTEMPTS + 1):

        # =========================================
        # GENERATE UI
        # =========================================

        try:

            result = run_agent(
                prompt=prompt,
                response_model=UiResponse
            )

            # =========================================
            # SUCCESS
            # =========================================

            return result

        except Exception as e:

            # =========================================
            # DEBUG ERROR
            # =========================================

            print(
                f"\n========== UI ATTEMPT "
                f"{attempt}/{MAX_UI_ATTEMPTS} FAILED =========="
            )

            print(
                f"ERROR TYPE: {type(e).__name__}"
            )

            print(
                f"ERROR: {str(e)}"
            )

            # =========================================
            # MAX ATTEMPTS REACHED
            # =========================================

            if attempt == MAX_UI_ATTEMPTS:

                raise ValueError(
                    "UI Agent failed to generate a valid "
                    "UiResponse after "
                    f"{MAX_UI_ATTEMPTS} attempts."
                ) from e

            # =========================================
            # CORRECTION PROMPT
            # =========================================

            prompt = f"""
You previously attempted to generate a UI design.

The generated response was invalid.

Project:
{project_idea}

Requirements:
{requirements.model_dump_json()}

Technology:
{technology.model_dump_json()}

Architecture:
{architecture.model_dump_json()}

API Design:
{api.model_dump_json()}

ERROR:

{str(e)}

Generate the UI design again.

STRICT RULES:

1. Return ONLY one valid JSON object.

2. Do NOT return any text before the JSON.

3. Do NOT return any text after the JSON.

4. Do NOT return explanations.

5. Do NOT return validation notes.

6. Do NOT return headings.

7. Do NOT return markdown.

8. Do NOT use ```json.

9. The response MUST end immediately after the final JSON object.

10. design_style MUST be a string.

11. navigation MUST be an array of strings.

12. pages MUST be an array of objects.

13. Every page object MUST contain ONLY:
    page_name
    purpose
    components

14. page_name MUST be a string.

15. purpose MUST be a string.

16. components MUST be an array of strings.

17. Never return objects inside components.

18. Never return extra fields.

19. Do not create unnecessary pages.

20. Every page must be supported by the requirements.

21. Navigation items must correspond to actual functionality.

EXPECTED STRUCTURE:

{{
    "design_style": "Modern",
    "navigation": [
        "Dashboard"
    ],
    "pages": [
        {{
            "page_name": "Dashboard",
            "purpose": "Display important project information",
            "components": [
                "Summary",
                "Recent Activity"
            ]
        }}
    ]
}}

IMPORTANT:

Return ONLY the JSON object.

Do not perform a validation explanation.

Do not write:

"Final Validation"

Do not write:

"1. design_style is a string"

Do not write anything after the closing JSON object.
"""

    # =========================================
    # LOOP ENDED WITHOUT SUCCESS
    # =========================================

    raise ValueError(
        "UI Agent failed to generate a valid UI design."
    )


# ============================================================
# STANDALONE TEST
# ============================================================

# if __name__ == "__main__":

#     print(
#         "\n========== UI AGENT TEST =========="
#     )

#     test_project = """
#     Build a college campus management system where students can
#     view courses, check attendance, view examination results,
#     manage fees, and access academic information.
#     """

#     try:

#         result = generate_ui(

#             project_idea=test_project,

#             requirements=RequirementResponse(
#                 project_name="Campus Management System",

#                 actors=[
#                     "Student",
#                     "Teacher",
#                     "Administrator"
#                 ],

#                 modules=[
#                     "Student Management",
#                     "Course Management",
#                     "Attendance",
#                     "Examinations",
#                     "Fees"
#                 ],

#                 functional_requirements=[
#                     "Students can view courses",
#                     "Students can view attendance",
#                     "Students can view examination results",
#                     "Students can manage fees"
#                 ],

#                 non_functional_requirements=[
#                     "The system should be responsive",
#                     "The system should be secure"
#                 ]
#             ),

#             technology=TechnologyResponse(
#                 frontend=[
#                     "React"
#                 ],

#                 backend=[
#                     "FastAPI"
#                 ],

#                 database=[
#                     "PostgreSQL"
#                 ],

#                 tools=[
#                     "Git"
#                 ],

#                 deployment=[
#                     "Cloud"
#                 ]
#             ),

#             architecture=ArchitectureResponse(
#                 architecture_style="Layered Architecture",

#                 frontend_layer=[
#                     "React frontend"
#                 ],

#                 backend_layer=[
#                     "FastAPI backend"
#                 ],

#                 database_layer=[
#                     "PostgreSQL"
#                 ],

#                 ai_layer=[],

#                 deployment_layer=[
#                     "Cloud deployment"
#                 ]
#             ),

#             api=ApiResponse(
#                 base_url="/api",

#                 apis=[]
#             )
#         )

#         # =========================================
#         # TEST PASSED
#         # =========================================

#         print(
#             "\n========== UI TEST PASSED =========="
#         )

#         print(
#             result.model_dump_json(
#                 indent=2
#             )
#         )

#     except Exception as e:

#         # =========================================
#         # TEST FAILED
#         # =========================================

#         print(
#             "\n========== UI TEST FAILED =========="
#         )

#         print(
#             f"ERROR TYPE: {type(e).__name__}"
#         )

#         print(
#             f"ERROR: {str(e)}"
#         )

#         if e.__cause__:

#             print(
#                 f"ORIGINAL ERROR: {str(e.__cause__)}"
#             )