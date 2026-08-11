from models.response_models import DatabaseResponse


def validate_database(database: DatabaseResponse):

    tables = set(database.tables)

    errors = []

    # =====================================================
    # BASIC TABLE VALIDATION
    # =====================================================

    if len(database.tables) != len(set(database.tables)):

        errors.append(
            "Duplicate table names detected."
        )

    # =====================================================
    # BUILD PRIMARY KEY MAP
    # =====================================================

    primary_keys = {}

    for primary_key in database.primary_keys:

        try:

            table_name, column_name = primary_key.split(
                ".",
                1
            )

        except ValueError:

            errors.append(
                f"Invalid primary key format: {primary_key}"
            )

            continue

        if not table_name or not column_name:

            errors.append(
                f"Invalid primary key format: {primary_key}"
            )

            continue

        if table_name not in tables:

            errors.append(
                f"Primary key references unknown table: "
                f"{table_name}"
            )

            continue

        if table_name in primary_keys:

            errors.append(
                f"Table has multiple primary keys defined: "
                f"{table_name}"
            )

            continue

        primary_keys[table_name] = column_name

    # =====================================================
    # EVERY TABLE MUST HAVE PRIMARY KEY
    # =====================================================

    for table in tables:

        if table not in primary_keys:

            errors.append(
                f"Table has no primary key: {table}"
            )

    # =====================================================
    # FOREIGN KEY VALIDATION
    # =====================================================

    foreign_key_pairs = set()

    for foreign_key in database.foreign_keys:

        try:

            child, parent = foreign_key.split(
                " -> ",
                1
            )

            child_table, child_column = child.split(
                ".",
                1
            )

            parent_table, parent_column = parent.split(
                ".",
                1
            )

        except ValueError:

            errors.append(
                f"Invalid foreign key format: {foreign_key}"
            )

            continue

        # -------------------------------------------------
        # Empty values
        # -------------------------------------------------

        if (
            not child_table
            or not child_column
            or not parent_table
            or not parent_column
        ):

            errors.append(
                f"Invalid foreign key format: {foreign_key}"
            )

            continue

        # -------------------------------------------------
        # Duplicate FK
        # -------------------------------------------------

        foreign_key_key = (
            child_table,
            child_column,
            parent_table,
            parent_column
        )

        if foreign_key_key in foreign_key_pairs:

            errors.append(
                f"Duplicate foreign key: {foreign_key}"
            )

        else:

            foreign_key_pairs.add(
                foreign_key_key
            )

        # -------------------------------------------------
        # Child table exists
        # -------------------------------------------------

        if child_table not in tables:

            errors.append(
                f"Foreign key references unknown child table: "
                f"{child_table}"
            )

            continue

        # -------------------------------------------------
        # Parent table exists
        # -------------------------------------------------

        if parent_table not in tables:

            errors.append(
                f"Foreign key references unknown parent table: "
                f"{parent_table}"
            )

            continue

        # -------------------------------------------------
        # Parent has PK
        # -------------------------------------------------

        if parent_table not in primary_keys:

            errors.append(
                f"Foreign key references parent table "
                f"without primary key: {parent_table}"
            )

            continue

        # -------------------------------------------------
        # Parent column must be PK
        # -------------------------------------------------

        expected_primary_key = primary_keys[
            parent_table
        ]

        if parent_column != expected_primary_key:

            errors.append(
                f"Foreign key references non-primary-key "
                f"column: {foreign_key}. "
                f"Expected "
                f"{parent_table}.{expected_primary_key}"
            )

        # -------------------------------------------------
        # Child PK cannot normally be FK
        # -------------------------------------------------

        if (
            child_table in primary_keys
            and child_column == primary_keys[child_table]
            and child_table != parent_table
        ):

            errors.append(
                f"Child primary key is being used as a "
                f"foreign key: {foreign_key}"
            )

    # =====================================================
    # HELPER FUNCTION
    # =====================================================

    def has_fk_to(
        child_table_name,
        parent_table_name
    ):

        """
        Check whether child_table_name has a foreign key
        referencing parent_table_name.
        """

        for foreign_key in database.foreign_keys:

            try:

                child, parent = foreign_key.split(
                    " -> ",
                    1
                )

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

            if (
                child_table.lower()
                == child_table_name.lower()
                and
                parent_table.lower()
                == parent_table_name.lower()
            ):

                return True

        return False

    # =====================================================
    # RELATIONSHIP VALIDATION
    # =====================================================

    table_names_lower = {
        table.lower(): table
        for table in tables
    }

    for relationship in database.relationships:

        try:

            relationship = relationship.strip()

            # -------------------------------------------------
            # Basic format
            # -------------------------------------------------

            if " -> " not in relationship:

                errors.append(
                    f"Invalid relationship format: "
                    f"{relationship}"
                )

                continue

            left_side, right_side = relationship.split(
                " -> ",
                1
            )

            left_table = left_side.strip()

            # -------------------------------------------------
            # Relationship type
            # -------------------------------------------------

            if (
                "(" not in right_side
                or not right_side.endswith(")")
            ):

                errors.append(
                    f"Relationship missing relationship type: "
                    f"{relationship}"
                )

                continue

            right_table = right_side.split(
                " (",
                1
            )[0].strip()

            relationship_type = (
                right_side.split(
                    " (",
                    1
                )[1]
                .rstrip(")")
                .strip()
            )

            # -------------------------------------------------
            # Valid relationship types
            # -------------------------------------------------

            valid_relationship_types = {
                "One-to-One",
                "One-to-Many",
                "Many-to-One",
                "Many-to-Many"
            }

            if relationship_type not in valid_relationship_types:

                errors.append(
                    f"Invalid relationship type: "
                    f"{relationship_type}. "
                    f"Relationship: {relationship}"
                )

                continue

            # -------------------------------------------------
            # Table existence
            # -------------------------------------------------

            if left_table.lower() not in table_names_lower:

                errors.append(
                    f"Relationship references unknown table: "
                    f"{left_table}"
                )

                continue

            if right_table.lower() not in table_names_lower:

                errors.append(
                    f"Relationship references unknown table: "
                    f"{right_table}"
                )

                continue

            actual_left_table = table_names_lower[
                left_table.lower()
            ]

            actual_right_table = table_names_lower[
                right_table.lower()
            ]

            # =================================================
            # ONE-TO-MANY
            # =================================================

            if relationship_type == "One-to-Many":

                matching_fk = has_fk_to(
                    actual_right_table,
                    actual_left_table
                )

                if not matching_fk:

                    errors.append(
                        f"One-to-Many relationship "
                        f"has no matching foreign key: "
                        f"{relationship}"
                    )

            # =================================================
            # MANY-TO-ONE
            # =================================================

            elif relationship_type == "Many-to-One":

                matching_fk = has_fk_to(
                    actual_left_table,
                    actual_right_table
                )

                if not matching_fk:

                    errors.append(
                        f"Many-to-One relationship "
                        f"has no matching foreign key: "
                        f"{relationship}"
                    )

            # =================================================
            # ONE-TO-ONE
            # =================================================

            elif relationship_type == "One-to-One":

                matching_fk = (
                    has_fk_to(
                        actual_left_table,
                        actual_right_table
                    )
                    or
                    has_fk_to(
                        actual_right_table,
                        actual_left_table
                    )
                )

                if not matching_fk:

                    errors.append(
                        f"One-to-One relationship "
                        f"has no matching foreign key: "
                        f"{relationship}"
                    )

            # =================================================
            # MANY-TO-MANY
            # =================================================

            elif relationship_type == "Many-to-Many":

                left_parent = actual_left_table.lower()
                right_parent = actual_right_table.lower()

                junction_found = False

                # -------------------------------------------------
                # Search every table for a genuine junction table
                # -------------------------------------------------

                for possible_junction in tables:

                    junction_name = possible_junction.lower()

                    # A junction table cannot be either parent
                    if junction_name in {
                        left_parent,
                        right_parent
                    }:

                        continue

                    # ---------------------------------------------
                    # Junction must reference LEFT parent
                    # ---------------------------------------------

                    references_left = has_fk_to(
                        junction_name,
                        left_parent
                    )

                    # ---------------------------------------------
                    # Junction must reference RIGHT parent
                    # ---------------------------------------------

                    references_right = has_fk_to(
                        junction_name,
                        right_parent
                    )

                    # ---------------------------------------------
                    # Genuine junction table found
                    # ---------------------------------------------

                    if (
                        references_left
                        and
                        references_right
                    ):

                        junction_found = True

                        break

                # -------------------------------------------------
                # No valid junction table
                # -------------------------------------------------

                if not junction_found:

                    errors.append(
                        f"Many-to-Many relationship requires "
                        f"a junction table with foreign keys "
                        f"to both participating tables: "
                        f"{relationship}"
                    )

        except Exception:

            errors.append(
                f"Unable to validate relationship: "
                f"{relationship}"
            )

    # =====================================================
    # INDEX VALIDATION
    # =====================================================

    index_names = set()

    for index in database.indexes:

        if not isinstance(index, str):

            errors.append(
                f"Invalid index format: {index}"
            )

            continue

        if not index.strip():

            errors.append(
                "Invalid empty index."
            )

            continue

        if index in index_names:

            errors.append(
                f"Duplicate index: {index}"
            )

        else:

            index_names.add(index)

    # =====================================================
    # FINAL RESULT
    # =====================================================

    if errors:

        return False, errors

    return True, []


# =========================================================
# LOCAL TESTS
# =========================================================

if __name__ == "__main__":

    # =====================================================
    # TEST 1 — VALID DATABASE
    # =====================================================

    valid_database = DatabaseResponse(
        database_name="test_database",

        tables=[
            "users",
            "roles",
            "user_roles"
        ],

        primary_keys=[
            "users.user_id",
            "roles.role_id",
            "user_roles.user_role_id"
        ],

        foreign_keys=[
            "user_roles.user_id -> users.user_id",
            "user_roles.role_id -> roles.role_id"
        ],

        relationships=[
            "users -> user_roles (One-to-Many)",
            "roles -> user_roles (One-to-Many)",
            "users -> roles (Many-to-Many)"
        ],

        indexes=[
            "users_email_idx"
        ]
    )

    is_valid, errors = validate_database(
        valid_database
    )

    print("\n========================================")
    print("TEST 1 — VALID DATABASE")
    print("========================================")

    print("VALID:", is_valid)

    if errors:

        print("\nERRORS:")

        for error in errors:

            print("-", error)

    else:

        print("No validation errors.")

    # =====================================================
    # TEST 2 — INVALID FOREIGN KEY
    # =====================================================

    invalid_foreign_key_database = DatabaseResponse(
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
            "orders.user_id -> customers.customer_id"
        ],

        relationships=[],

        indexes=[]
    )

    is_valid, errors = validate_database(
        invalid_foreign_key_database
    )

    print("\n========================================")
    print("TEST 2 — INVALID FOREIGN KEY")
    print("========================================")

    print("VALID:", is_valid)

    if errors:

        print("\nERRORS:")

        for error in errors:

            print("-", error)

    else:

        print("No validation errors.")

    # =====================================================
    # TEST 3 — INVALID MANY-TO-MANY
    # =====================================================

    invalid_many_to_many_database = DatabaseResponse(
        database_name="test_database",

        tables=[
            "users",
            "roles"
        ],

        primary_keys=[
            "users.user_id",
            "roles.role_id"
        ],

        foreign_keys=[],

        relationships=[
            "users -> roles (Many-to-Many)"
        ],

        indexes=[]
    )

    is_valid, errors = validate_database(
        invalid_many_to_many_database
    )

    print("\n========================================")
    print("TEST 3 — INVALID MANY-TO-MANY")
    print("========================================")

    print("VALID:", is_valid)

    if errors:

        print("\nERRORS:")

        for error in errors:

            print("-", error)

    else:

        print("No validation errors.")