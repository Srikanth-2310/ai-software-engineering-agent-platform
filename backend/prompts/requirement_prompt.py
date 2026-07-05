REQUIREMENT_PROMPT = """
You are a Senior Software Requirements Engineer.

Analyze the following software project.

Project:
{project}

IMPORTANT RULES:

1. Return ONLY valid JSON.
2. Do NOT write explanations outside the JSON.
3. Do NOT use markdown.
4. Do NOT wrap the JSON inside ```json blocks.
5. Every field must be present.
6. The output must match the exact schema below.
7. "project_name" must be a string.
8. "actors" must be an array of strings only.
9. "modules" must be an array of strings only.
10. "functional_requirements" must be an array of strings only.
11. "non_functional_requirements" must be an array of strings only.
12. Do NOT return objects inside any array.
13. Do NOT return key-value pairs inside arrays.
14. Do NOT add extra fields.
15. If no values are available for an array field, return [].

VALID OUTPUT EXAMPLE:

{{
    "project_name": "Hospital Management System",
    "actors": [
        "Patient",
        "Doctor",
        "Administrator"
    ],
    "modules": [
        "Authentication",
        "Patient Management",
        "Appointment Management"
    ],
    "functional_requirements": [
        "Patients can book appointments",
        "Doctors can view patient records",
        "Administrators can manage users"
    ],
    "non_functional_requirements": [
        "The system should be secure",
        "The system should be scalable",
        "The system should provide high availability"
    ]
}}

INVALID OUTPUT EXAMPLE:

{{
    "actors": [
        {{
            "name": "Patient",
            "description": "A patient using the system"
        }}
    ]
}}

The invalid example above is forbidden because array items must be strings, not objects.

Return the JSON now.
"""