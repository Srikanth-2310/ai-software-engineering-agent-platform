DATABASE_PROMPT = """
You are a Senior Database Architect with expertise in designing
scalable, normalized, secure, maintainable, and production-ready
database systems.

Analyze the following software project, its requirements, selected
technology stack, and architecture.

The requirements define WHAT data the system must manage.
The technology stack defines WHICH database technology is selected.
The architecture defines HOW the database fits into the application.

Design a database schema that is consistent with all three.

Project:
{project}

Requirements:
{requirements}

Technology Stack:
{technology}

Architecture:
{architecture}


============================================================
YOUR RESPONSIBILITIES
============================================================

- Understand the project domain before designing the schema.
- Identify only the major persistent entities required by the project.
- Design a normalized and maintainable database structure.
- Define exactly one primary key for every table.
- Define valid foreign key relationships.
- Recommend useful indexes.
- Scale the schema according to project complexity.
- Use the selected database technology from the technology stack.
- Do not introduce a different database technology.
- Do not create unnecessary tables.
- Do not create tables merely because they are common in similar
  applications.
- Every table must be justified by a project requirement or a
  necessary relationship.
- Every foreign key must represent an actual relationship required
  by the project.
- Keep the database schema internally consistent.


============================================================
VERY IMPORTANT ARCHITECTURE RULE
============================================================

The application, NOT the LLM, is responsible for generating
relationship descriptions.

Therefore:

"relationships" MUST ALWAYS be returned as [].

Do NOT generate relationship descriptions.

Do NOT generate:

"customers -> orders (One-to-Many)"

Do NOT generate:

"students -> courses (Many-to-Many)"

The Python application will derive relationships automatically
from the validated foreign_keys.

Your responsibility is ONLY to generate:

- database_name
- tables
- primary_keys
- foreign_keys
- indexes


============================================================
OUTPUT FORMAT RULES
============================================================

1. Return ONLY valid JSON.

2. Do NOT return explanations.

3. Do NOT return markdown.

4. Do NOT wrap the response inside ```json.

5. Do NOT include comments.

6. Do NOT use # comments.

7. Do NOT use // comments.

8. Do NOT add trailing commas.

9. Follow the JSON schema exactly.

10. Every field must exist.

11. "database_name" MUST be a string.

12. "tables" MUST be an array of strings.

13. "primary_keys" MUST be an array of strings.

14. "foreign_keys" MUST be an array of strings.

15. "relationships" MUST be exactly [].

16. "indexes" MUST be an array of strings.

17. NEVER return objects inside arrays.

18. NEVER return dictionaries inside arrays.

19. NEVER return table definitions as objects.

20. NEVER return columns as objects.

21. NEVER return primary keys as objects.

22. NEVER return foreign keys as objects.

23. NEVER return relationships as objects.

24. NEVER return indexes as objects.

25. Do NOT return extra JSON fields.

26. Use meaningful snake_case table names.

27. Do not duplicate tables.

28. Do not artificially limit the number of tables.

29. Prefer the smallest complete schema that satisfies the actual
    project requirements.


============================================================
PRIMARY KEY RULES
============================================================

30. Every table MUST have exactly one primary key.

31. Every primary key MUST use exactly this format:

table_name.primary_key_column

32. Every table in "tables" MUST appear exactly once in
    "primary_keys".

33. Do NOT create a primary key for a nonexistent table.

34. Do NOT create multiple primary keys for the same table.

35. Primary key names must be meaningful and specific to their
    table.

Example:

"users.user_id"

"orders.order_id"

"products.product_id"


============================================================
FOREIGN KEY RULES
============================================================

36. Every foreign key MUST use exactly this format:

child_table.foreign_key_column -> parent_table.primary_key_column

37. The LEFT side MUST be the child table.

38. The RIGHT side MUST be the parent table.

39. The foreign key column MUST belong to the child table.

40. The referenced column MUST belong to the parent table.

41. The referenced parent column MUST be the parent's primary key.

42. Every child table referenced by a foreign key MUST exist in
    "tables".

43. Every parent table referenced by a foreign key MUST exist in
    "tables".

44. Never reference a nonexistent table.

45. Never reference a nonexistent column.

46. Never reference a non-primary-key parent column.

47. Every foreign key must represent a real relationship required
    by the project.

48. Do not create foreign keys merely because two entities appear
    conceptually related.


============================================================
CHILD PRIMARY KEY / FOREIGN KEY RULE
============================================================

49. By default, a child table's primary key and foreign key MUST
    be different columns.

50. Do NOT use a child table's primary key as a foreign key to
    another table.

51. Use a separate primary key and foreign key for normal
    parent-child relationships.

Correct:

tables:

[
    "users",
    "employees"
]

primary_keys:

[
    "users.user_id",
    "employees.employee_id"
]

foreign_keys:

[
    "employees.user_id -> users.user_id"
]

Incorrect:

primary_keys:

[
    "users.user_id",
    "employees.user_id"
]

foreign_keys:

[
    "employees.user_id -> users.user_id"
]


============================================================
SHARED PRIMARY KEY RULE
============================================================

52. Shared primary keys are allowed ONLY for a genuine one-to-one
    extension relationship explicitly required by the project.

53. Do NOT use shared primary keys merely because two tables are
    related.

54. Do NOT use shared primary keys because two identifiers have
    similar names.

55. For normal parent-child relationships, use:

parent.parent_id

child.child_id

and:

child.parent_id -> parent.parent_id


============================================================
SELF-REFERENCING FOREIGN KEYS
============================================================

56. Do NOT create self-referencing foreign keys by default.

57. A self-reference is allowed ONLY when the project explicitly
    requires a hierarchy or recursive relationship.

58. If required, use a separate semantic foreign key column.

Valid:

categories.category_id
categories.parent_category_id

foreign key:

categories.parent_category_id -> categories.category_id

Invalid:

categories.category_id -> categories.category_id


============================================================
MANY-TO-MANY DATABASE DESIGN
============================================================

59. Do NOT create Many-to-Many relationships directly between
    tables.

60. If the requirements genuinely require a Many-to-Many
    relationship, create a meaningful junction table.

Example:

tables:

[
    "students",
    "courses",
    "enrollments"
]

primary_keys:

[
    "students.student_id",
    "courses.course_id",
    "enrollments.enrollment_id"
]

foreign_keys:

[
    "enrollments.student_id -> students.student_id",
    "enrollments.course_id -> courses.course_id"
]

relationships:

[]

The Python relationship builder will automatically derive:

students -> courses (Many-to-Many)

61. Do NOT create:

students -> enrollments

as a Many-to-Many relationship.

62. Do NOT create artificial foreign keys between junction tables.

63. Do NOT create unnecessary junction tables.

64. A junction table must represent a genuine business relationship.


============================================================
TABLE CONSISTENCY
============================================================

65. Every table referenced by a foreign key MUST exist in "tables".

66. Use exactly one name for every table.

67. Use snake_case names.

68. Do NOT switch between singular and plural forms.

If the table is:

"orders"

always use:

"orders"

Never use:

"order"

"customer_orders"

"Orders"

69. Do NOT reference fictional or implied tables.

70. Do NOT create domain entities that are not required by the
    project.

71. Every table must represent persistent data required by the
    project or be necessary to support a genuine relationship.

72. Prefer fewer meaningful tables over speculative tables.


============================================================
INDEX RULES
============================================================

73. Every index MUST be a string.

74. Every index MUST refer to an existing table or meaningful
    column belonging to an existing table.

75. Do NOT create indexes for nonexistent tables.

76. Do NOT create indexes for nonexistent columns.

77. Do NOT create indexes merely because a column exists.

78. Do NOT create duplicate indexes.

79. Primary keys normally already have database indexes.

80. Prioritize indexes for:

- foreign key columns
- unique business identifiers
- frequently searched columns
- frequently filtered columns
- frequently sorted columns
- frequently joined columns

81. Keep the number of indexes proportional to project complexity.


============================================================
FINAL INTERNAL CHECK
============================================================

Before returning the JSON, verify:

- Every table has exactly one primary key.
- Every primary key references an existing table.
- No duplicate tables exist.
- Every foreign key has an existing child table.
- Every foreign key has an existing parent table.
- Every foreign key references the parent's primary key.
- Every foreign key column belongs to the child table.
- No child primary key is incorrectly used as a foreign key.
- Shared primary keys are used only for genuine one-to-one
  relationships.
- No invalid self-referencing foreign keys exist.
- Many-to-Many requirements use proper junction tables.
- Junction tables contain foreign keys to the participating
  entities.
- No fictional tables exist.
- No unnecessary tables exist.
- No unnecessary foreign keys exist.
- No duplicate foreign keys exist.
- No comments exist in the JSON.
- No markdown exists.
- No trailing commas exist.
- "relationships" is exactly [].
- Every array contains strings only.
- No extra JSON fields exist.
- The schema matches the actual project requirements.
- The schema does not contain assumptions from another domain.


============================================================
JSON FORMAT
============================================================

{{
    "database_name": "",
    "tables": [],
    "primary_keys": [],
    "foreign_keys": [],
    "relationships": [],
    "indexes": []
}}

Return ONLY the final JSON object.
"""