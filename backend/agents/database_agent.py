from agents.base_agent import run_agent

from prompts.database_prompt import DATABASE_PROMPT

from validators.database_validator import validate_database
from validators.relationship_builder import build_relationships

from models.response_models import (
    DatabaseResponse,
    RequirementResponse,
    TechnologyResponse,
    ArchitectureResponse,
)


MAX_DATABASE_ATTEMPTS = 3


def generate_database(
    project_idea: str,
    requirements: RequirementResponse,
    technology: TechnologyResponse,
    architecture: ArchitectureResponse
):

    # =========================================
    # INITIAL DATABASE PROMPT
    # =========================================

    prompt = DATABASE_PROMPT.format(
        project=project_idea,
        requirements=requirements.model_dump_json(),
        technology=technology.model_dump_json(),
        architecture=architecture.model_dump_json()
    )

    # =========================================
    # DATABASE GENERATION / VALIDATION LOOP
    # =========================================

    for attempt in range(
        1,
        MAX_DATABASE_ATTEMPTS + 1
    ):

        # =========================================
        # COMMENTED DEBUG OUTPUT
        # =========================================

        # print(
        #     f"\n========== DATABASE AGENT ATTEMPT "
        #     f"{attempt}/{MAX_DATABASE_ATTEMPTS} =========="
        # )

        # =========================================
        # STEP 1 — GENERATE DATABASE DESIGN
        # =========================================

        try:

            database_result = run_agent(
                prompt=prompt,
                response_model=DatabaseResponse
            )

        except Exception as e:

            # =========================================
            # COMMENTED DEBUG OUTPUT
            # =========================================

            # print(
            #     "\n========== DATABASE GENERATION FAILED =========="
            # )

            # print(str(e))

            if attempt == MAX_DATABASE_ATTEMPTS:

                raise ValueError(
                    "Database Agent failed to generate a "
                    "valid DatabaseResponse after "
                    f"{MAX_DATABASE_ATTEMPTS} attempts."
                ) from e

            # =========================================
            # CORRECTION PROMPT — GENERATION ERROR
            # =========================================

            prompt = f"""
You previously attempted to generate a database schema.

The generated response failed DatabaseResponse validation.

Project:
{project_idea}

Requirements:
{requirements.model_dump_json()}

Technology Stack:
{technology.model_dump_json()}

Architecture:
{architecture.model_dump_json()}

VALIDATION ERROR:

{str(e)}

Generate the database schema again.

IMPORTANT:

1. Return ONLY valid JSON.

2. Follow the DatabaseResponse schema exactly.

3. database_name MUST be a string.

4. tables MUST be an array of strings.

5. primary_keys MUST be an array of strings.

6. foreign_keys MUST be an array of strings.

7. relationships MUST be an array of strings.

8. indexes MUST be an array of strings.

9. NEVER return objects inside arrays.

10. NEVER return dictionaries inside arrays.

11. Primary keys MUST use:

table_name.primary_key_column

12. Foreign keys MUST use:

child_table.foreign_key_column -> parent_table.primary_key_column

13. Every referenced table must exist.

14. Every referenced parent column must be the parent's primary key.

15. Do not use a child primary key as a foreign key unless it is a
genuine shared-primary-key relationship.

16. Use meaningful snake_case table names.

17. Do not create unnecessary tables.

18. Do not create fictional tables.

IMPORTANT:

The application automatically generates the relationships field
from the foreign_keys field.

Therefore:

"relationships" MUST ALWAYS be [].

Do NOT generate relationships yourself.

Return ONLY the corrected JSON object.

EXPECTED STRUCTURE:

{{
    "database_name": "example_database",
    "tables": [
        "users",
        "orders"
    ],
    "primary_keys": [
        "users.user_id",
        "orders.order_id"
    ],
    "foreign_keys": [
        "orders.user_id -> users.user_id"
    ],
    "relationships": [],
    "indexes": [
        "users_email_idx"
    ]
}}

Return ONLY the corrected JSON object.
"""

            continue

        # =========================================
        # STEP 2 — SHOW RAW LLM OUTPUT
        # =========================================

        # print(
        #     "\n========== DATABASE OUTPUT FROM LLM =========="
        # )

        # print(
        #     database_result.model_dump_json(indent=2)
        # )

        # =========================================
        # STEP 3 — VALIDATE CORE DATABASE SCHEMA
        #
        # IMPORTANT:
        # Relationships are still [] here.
        #
        # We validate:
        # - tables
        # - primary keys
        # - foreign keys
        # - indexes
        # =========================================

        is_valid, errors = validate_database(
            database_result
        )

        # =========================================
        # STEP 4 — DATABASE VALID
        # =========================================

        if is_valid:

            # =========================================
            # COMMENTED DEBUG OUTPUT
            # =========================================

            # print(
            #     "\n========== DATABASE CORE VALIDATION PASSED =========="
            # )

            # print(
            #     f"Valid database generated on attempt "
            #     f"{attempt}."
            # )

            # =========================================
            # STEP 5 — GENERATE RELATIONSHIPS
            #
            # Relationship generation is deterministic.
            # It does NOT use the LLM.
            # =========================================

            generated_relationships = build_relationships(
                database_result
            )

            database_result.relationships = (
                generated_relationships
            )

            # =========================================
            # STEP 6 — SHOW RELATIONSHIPS
            # =========================================

            # print(
            #     "\n========== GENERATED RELATIONSHIPS =========="
            # )

            # for relationship in generated_relationships:
            #
            #     print(
            #         f"- {relationship}"
            #     )

            # =========================================
            # STEP 7 — FINAL VALIDATION
            #
            # Validate again after relationships
            # have been added.
            # =========================================

            final_valid, final_errors = validate_database(
                database_result
            )

            if not final_valid:

                # =========================================
                # COMMENTED DEBUG OUTPUT
                # =========================================

                # print(
                #     "\n========== FINAL DATABASE VALIDATION FAILED =========="
                # )

                # for error in final_errors:
                #
                #     print(
                #         f"- {error}"
                #     )

                # -----------------------------------------
                # Retry if possible
                # -----------------------------------------

                if attempt == MAX_DATABASE_ATTEMPTS:

                    raise ValueError(
                        "Database Agent generated a schema "
                        "that failed final validation after "
                        f"{MAX_DATABASE_ATTEMPTS} attempts."
                    )

                validation_errors = "\n".join(
                    f"- {error}"
                    for error in final_errors
                )

                prompt = f"""
You previously generated a database schema.

Project:
{project_idea}

Requirements:
{requirements.model_dump_json()}

Technology Stack:
{technology.model_dump_json()}

Architecture:
{architecture.model_dump_json()}

Previous Database Schema:
{database_result.model_dump_json()}

The schema failed final deterministic validation.

VALIDATION ERRORS:

{validation_errors}

Correct the database schema.

IMPORTANT RULES:

1. Return ONLY valid JSON.

2. Follow the DatabaseResponse schema exactly.

3. Every table must have exactly one primary key.

4. Every primary key MUST use:

table_name.primary_key_column

5. Every foreign key MUST use:

child_table.foreign_key_column -> parent_table.primary_key_column

6. Every child table must exist.

7. Every parent table must exist.

8. Every referenced parent column must be the parent's primary key.

9. Never use a child primary key as a foreign key unless there is a
genuine shared-primary-key relationship.

10. Do not create fictional tables.

11. Do not create unnecessary tables.

12. Use exact snake_case table names.

13. Do not duplicate tables.

14. Do not create artificial foreign keys.

15. Every foreign key must represent a real project requirement.

16. Every index must reference an existing table or meaningful column.

17. NEVER return objects inside arrays.

18. NEVER return dictionaries inside arrays.

IMPORTANT RELATIONSHIP RULE:

The application automatically generates the "relationships" field
from the foreign_keys field.

Therefore:

"relationships" MUST ALWAYS be [].

Do NOT generate relationships yourself.

The application will generate:

One-to-Many relationships from foreign keys.

Many-to-Many relationships only when a genuine junction table
references two participating parent tables.

EXPECTED JSON:

{{
    "database_name": "example_database",
    "tables": [
        "users",
        "orders"
    ],
    "primary_keys": [
        "users.user_id",
        "orders.order_id"
    ],
    "foreign_keys": [
        "orders.user_id -> users.user_id"
    ],
    "relationships": [],
    "indexes": [
        "users_email_idx"
    ]
}}

Return ONLY the corrected JSON object.
"""

                continue

            # =========================================
            # STEP 8 — FINAL SUCCESS
            # =========================================

            # print(
            #     "\n========== FINAL DATABASE VALIDATION PASSED =========="
            # )

            # print(
            #     "\n========== FINAL DATABASE OUTPUT =========="
            # )

            # print(
            #     database_result.model_dump_json(
            #         indent=2
            #     )
            # )

            return database_result

        # =========================================
        # STEP 9 — CORE VALIDATION FAILED
        # =========================================

        # print(
        #     "\n========== DATABASE VALIDATION FAILED =========="
        # )

        # for error in errors:
        #
        #     print(
        #         f"- {error}"
        #     )

        # =========================================
        # STEP 10 — MAX ATTEMPTS
        # =========================================

        if attempt == MAX_DATABASE_ATTEMPTS:

            raise ValueError(
                "Database Agent failed validation after "
                f"{MAX_DATABASE_ATTEMPTS} attempts."
            )

        # =========================================
        # STEP 11 — BUILD CORRECTION PROMPT
        # =========================================

        validation_errors = "\n".join(
            f"- {error}"
            for error in errors
        )

        prompt = f"""
You previously generated a database schema for the following project.

Project:
{project_idea}

Requirements:
{requirements.model_dump_json()}

Technology Stack:
{technology.model_dump_json()}

Architecture:
{architecture.model_dump_json()}

Previous Database Schema:
{database_result.model_dump_json()}

The database schema failed deterministic validation.

VALIDATION ERRORS:

{validation_errors}

Your task is to CORRECT the database schema.

IMPORTANT RULES:

1. Fix every validation error.

2. Preserve valid parts of the previous schema where possible.

3. Do not introduce unrelated tables.

4. Do not remove required entities.

5. Every table must have exactly one primary key.

6. Every primary key MUST use:

table_name.primary_key_column

7. Every foreign key MUST use:

child_table.foreign_key_column -> parent_table.primary_key_column

8. Every foreign key child table must exist.

9. Every foreign key parent table must exist.

10. Every referenced parent column must be the parent's primary key.

11. Do not use a child primary key as a foreign key unless a genuine
shared-primary-key relationship exists.

12. Do not create fictional tables.

13. Do not create unnecessary tables.

14. Use exact snake_case table names.

15. Do not duplicate tables.

16. Do not create artificial foreign keys.

17. Do not create foreign keys merely because entities appear related.

18. Every foreign key must represent a real project requirement.

19. Every index must reference an existing table or meaningful column.

20. NEVER return objects inside arrays.

21. NEVER return dictionaries inside arrays.

IMPORTANT RELATIONSHIP RULE:

The application automatically generates the "relationships" field
from the foreign_keys field.

Therefore:

"relationships" MUST ALWAYS be [].

Do NOT generate relationships yourself.

The application will generate relationships deterministically.

EXPECTED JSON:

{{
    "database_name": "example_database",
    "tables": [
        "users",
        "orders"
    ],
    "primary_keys": [
        "users.user_id",
        "orders.order_id"
    ],
    "foreign_keys": [
        "orders.user_id -> users.user_id"
    ],
    "relationships": [],
    "indexes": [
        "users_email_idx"
    ]
}}

Return ONLY the corrected JSON object.
"""

    # =========================================
    # SAFETY FALLBACK
    # =========================================

    raise ValueError(
        "Database Agent could not generate a valid "
        "database schema."
    )