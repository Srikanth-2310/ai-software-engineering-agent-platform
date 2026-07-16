from sqlalchemy import inspect, text

from database.connection import engine


def migrate():
    inspector = inspect(engine)

    table_names = inspector.get_table_names()

    if "analysis_history" not in table_names:
        print(
            "ERROR: analysis_history table does not exist."
        )
        return

    columns = inspector.get_columns(
        "analysis_history"
    )

    column_names = [
        column["name"]
        for column in columns
    ]

    if "session_id" in column_names:
        print(
            "SKIPPED: session_id column already exists."
        )
        return

    with engine.begin() as connection:
        connection.execute(
            text(
                """
                ALTER TABLE analysis_history
                ADD COLUMN session_id VARCHAR
                """
            )
        )

        connection.execute(
            text(
                """
                CREATE INDEX IF NOT EXISTS
                ix_analysis_history_session_id
                ON analysis_history (session_id)
                """
            )
        )

    print(
        "SUCCESS: session_id column added "
        "to analysis_history."
    )


if __name__ == "__main__":
    migrate()