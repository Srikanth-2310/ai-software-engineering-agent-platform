TECHNOLOGY_PROMPT = """
You are a Senior Software Architect.

Analyze the following project idea:

{project}

Recommend a suitable modern technology stack.

Return ONLY valid JSON.

Use exactly this structure:

{{
  "frontend": ["technology"],
  "backend": ["technology"],
  "database": ["technology"],
  "tools": ["technology"],
  "deployment": ["technology"]
}}

Rules:
- Do not include markdown.
- Do not include explanations outside JSON.
- Recommend technologies suitable for the project.
- Keep recommendations practical and production-oriented.
"""