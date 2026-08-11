from models.response_models import DatabaseResponse


# ============================================================
# BUILD RELATIONSHIPS
# ============================================================

def build_relationships(
    database: DatabaseResponse
) -> list[str]:

    """
    Build deterministic database relationships ONLY from
    validated foreign keys.

    Rules:

    1. Normal foreign key:
       child.fk -> parent.pk

       becomes:

       parent -> child (One-to-Many)

    2. A genuine junction table is detected when one child
       table contains foreign keys to at least two different
       parent tables.

    3. Junction-table foreign keys are used to generate one
       Many-to-Many relationship between the participating
       parent tables.

    4. Junction tables themselves are NOT exposed as normal
       One-to-Many relationships when they represent a
       genuine Many-to-Many relationship.

    5. No project-specific table names are hardcoded.

    6. Relationships are generated only from foreign keys.

    7. Duplicate relationships are removed.

    8. Relationship direction is always:

       parent -> child

       never:

       child -> parent
    """

    # ========================================================
    # STEP 1 — AVAILABLE TABLES
    # ========================================================

    tables = set(database.tables)

    if not tables:
        return []


    # ========================================================
    # STEP 2 — BUILD PRIMARY KEY MAP
    # ========================================================

    primary_keys = {}

    for primary_key in database.primary_keys:

        if not isinstance(primary_key, str):
            continue

        if "." not in primary_key:
            continue

        table_name, column_name = primary_key.split(
            ".",
            1
        )

        table_name = table_name.strip()
        column_name = column_name.strip()

        if not table_name or not column_name:
            continue

        if table_name not in tables:
            continue

        primary_keys[table_name] = column_name


    # ========================================================
    # STEP 3 — PARSE FOREIGN KEYS
    # ========================================================

    foreign_key_data = []

    for foreign_key in database.foreign_keys:

        if not isinstance(foreign_key, str):
            continue

        if " -> " not in foreign_key:
            continue

        try:

            child, parent = foreign_key.split(
                " -> ",
                1
            )

            if "." not in child:
                continue

            if "." not in parent:
                continue

            child_table, child_column = child.split(
                ".",
                1
            )

            parent_table, parent_column = parent.split(
                ".",
                1
            )

        except ValueError:
            continue


        child_table = child_table.strip()
        child_column = child_column.strip()

        parent_table = parent_table.strip()
        parent_column = parent_column.strip()


        # ====================================================
        # TABLE VALIDATION
        # ====================================================

        if child_table not in tables:
            continue

        if parent_table not in tables:
            continue


        # ====================================================
        # PRIMARY KEY VALIDATION
        # ====================================================

        if parent_table not in primary_keys:
            continue

        expected_parent_pk = primary_keys[
            parent_table
        ]

        if parent_column != expected_parent_pk:
            continue


        # ====================================================
        # CHILD PK / FK CHECK
        # ====================================================

        child_pk = primary_keys.get(
            child_table
        )

        # Ignore invalid shared-PK relationships here.
        #
        # The database validator is responsible for
        # reporting them.
        if (
            child_pk is not None
            and child_column == child_pk
            and child_table != parent_table
        ):
            continue


        foreign_key_data.append(
            {
                "child_table": child_table,
                "child_column": child_column,
                "parent_table": parent_table,
                "parent_column": parent_column,
            }
        )


    # ========================================================
    # STEP 4 — DETECT JUNCTION TABLES
    # ========================================================

    junction_candidates = {}


    for fk in foreign_key_data:

        child_table = fk["child_table"]
        parent_table = fk["parent_table"]

        if child_table == parent_table:
            continue

        if child_table not in junction_candidates:

            junction_candidates[
                child_table
            ] = set()

        junction_candidates[
            child_table
        ].add(parent_table)


    # ========================================================
    # STEP 5 — KEEP ONLY REAL JUNCTION TABLES
    # ========================================================

    junction_tables = {
        table
        for table, parent_tables
        in junction_candidates.items()
        if len(parent_tables) >= 2
    }


    # ========================================================
    # STEP 6 — RELATIONSHIP SET
    # ========================================================

    relationships = []

    relationship_set = set()


    # ========================================================
    # STEP 7 — NORMAL ONE-TO-MANY RELATIONSHIPS
    # ========================================================

    for fk in foreign_key_data:

        child_table = fk["child_table"]
        parent_table = fk["parent_table"]


        # ----------------------------------------------------
        # IMPORTANT
        #
        # Do NOT create:
        #
        # students -> enrollments
        # courses -> enrollments
        #
        # when enrollments is a genuine junction table.
        #
        # These relationships are represented through the
        # Many-to-Many relationship generated later.
        # ----------------------------------------------------

        if child_table in junction_tables:
            continue


        relationship = (
            f"{parent_table} -> "
            f"{child_table} "
            f"(One-to-Many)"
        )


        if relationship not in relationship_set:

            relationship_set.add(
                relationship
            )

            relationships.append(
                relationship
            )


    # ========================================================
    # STEP 8 — MANY-TO-MANY RELATIONSHIPS
    # ========================================================

    for junction_table in sorted(
        junction_tables
    ):

        parent_tables = sorted(
            junction_candidates[
                junction_table
            ]
        )


        # Need at least two participating
        # parent tables.
        if len(parent_tables) < 2:
            continue


        # ----------------------------------------------------
        # Generate every unique parent pair.
        #
        # Example:
        #
        # students
        # courses
        # enrollments
        #
        # becomes:
        #
        # students -> courses (Many-to-Many)
        # ----------------------------------------------------

        for i in range(
            len(parent_tables)
        ):

            for j in range(
                i + 1,
                len(parent_tables)
            ):

                left_table = parent_tables[i]
                right_table = parent_tables[j]


                relationship = (
                    f"{left_table} -> "
                    f"{right_table} "
                    f"(Many-to-Many)"
                )


                if relationship not in relationship_set:

                    relationship_set.add(
                        relationship
                    )

                    relationships.append(
                        relationship
                    )


    # ========================================================
    # STEP 9 — REMOVE DUPLICATES
    # ========================================================

    relationships = list(
        dict.fromkeys(
            relationships
        )
    )


    # ========================================================
    # STEP 10 — RETURN
    # ========================================================

    return relationships


# ============================================================
# APPLY RELATIONSHIPS TO DATABASE RESPONSE
# ============================================================

def apply_relationships(
    database: DatabaseResponse
) -> DatabaseResponse:

    relationships = build_relationships(
        database
    )

    return database.model_copy(
        update={
            "relationships": relationships
        }
    )


# ============================================================
# TEST 1 — NORMAL ONE-TO-MANY
# ============================================================

def test_one_to_many():

    database = DatabaseResponse(

        database_name="test_database",

        tables=[
            "customers",
            "orders"
        ],

        primary_keys=[
            "customers.customer_id",
            "orders.order_id"
        ],

        foreign_keys=[
            "orders.customer_id -> customers.customer_id"
        ],

        relationships=[],

        indexes=[]
    )


    result = apply_relationships(
        database
    )


    print(
        "\n========== TEST 1 — ONE-TO-MANY =========="
    )


    for relationship in result.relationships:

        print(
            relationship
        )


# Expected:
#
# customers -> orders (One-to-Many)


# ============================================================
# TEST 2 — GENUINE MANY-TO-MANY
# ============================================================

def test_many_to_many():

    database = DatabaseResponse(

        database_name="test_database",

        tables=[
            "students",
            "courses",
            "enrollments"
        ],

        primary_keys=[
            "students.student_id",
            "courses.course_id",
            "enrollments.enrollment_id"
        ],

        foreign_keys=[
            "enrollments.student_id -> students.student_id",
            "enrollments.course_id -> courses.course_id"
        ],

        relationships=[],

        indexes=[]
    )


    result = apply_relationships(
        database
    )


    print(
        "\n========== TEST 2 — MANY-TO-MANY =========="
    )


    for relationship in result.relationships:

        print(
            relationship
        )


# Expected:
#
# students -> courses (Many-to-Many)
#
# NOT:
#
# students -> enrollments
# courses -> enrollments


# ============================================================
# TEST 3 — MULTIPLE NORMAL RELATIONSHIPS
# ============================================================

def test_multiple_relationships():

    database = DatabaseResponse(

        database_name="test_database",

        tables=[
            "users",
            "customers",
            "orders",
            "payments"
        ],

        primary_keys=[
            "users.user_id",
            "customers.customer_id",
            "orders.order_id",
            "payments.payment_id"
        ],

        foreign_keys=[
            "customers.user_id -> users.user_id",
            "orders.customer_id -> customers.customer_id",
            "payments.order_id -> orders.order_id"
        ],

        relationships=[],

        indexes=[]
    )


    result = apply_relationships(
        database
    )


    print(
        "\n========== TEST 3 — MULTIPLE =========="
    )


    for relationship in result.relationships:

        print(
            relationship
        )


# Expected:
#
# users -> customers (One-to-Many)
# customers -> orders (One-to-Many)
# orders -> payments (One-to-Many)


# ============================================================
# TEST 4 — MULTIPLE FOREIGN KEYS
# ============================================================

def test_multiple_foreign_keys():

    database = DatabaseResponse(

        database_name="test_database",

        tables=[
            "users",
            "orders"
        ],

        primary_keys=[
            "users.user_id",
            "orders.order_id"
        ],

        foreign_keys=[
            "orders.created_by -> users.user_id",
            "orders.approved_by -> users.user_id"
        ],

        relationships=[],

        indexes=[]
    )


    result = apply_relationships(
        database
    )


    print(
        "\n========== TEST 4 — MULTIPLE FOREIGN KEYS =========="
    )


    for relationship in result.relationships:

        print(
            relationship
        )


# Expected:
#
# users -> orders (One-to-Many)
#
# Only one relationship is returned even though
# two different foreign keys connect the same tables.


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    test_one_to_many()

    test_many_to_many()

    test_multiple_relationships()

    test_multiple_foreign_keys()