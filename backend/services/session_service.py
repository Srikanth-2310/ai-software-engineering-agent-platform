from datetime import datetime, timezone

from sqlalchemy.orm import Session

from database.tables import ProjectSession


# =========================================================
# CREATE A NEW PROJECT SESSION
# =========================================================

def create_session(
    db: Session,
    user_id: int,
    project_idea: str
) -> ProjectSession:

    session = ProjectSession(
        user_id=user_id,
        project_idea=project_idea,
        status="ACTIVE"
    )

    db.add(session)
    db.commit()
    db.refresh(session)

    return session


# =========================================================
# GET SESSION BY PUBLIC SESSION ID
# =========================================================

def get_session_by_id(
    db: Session,
    session_id: str
) -> ProjectSession | None:

    return (
        db.query(ProjectSession)
        .filter(
            ProjectSession.session_id == session_id
        )
        .first()
    )


# =========================================================
# GET ALL SESSIONS
# =========================================================

def get_all_sessions(
    db: Session
) -> list[ProjectSession]:

    return (
        db.query(ProjectSession)
        .order_by(
            ProjectSession.created_at.desc()
        )
        .all()
    )


# =========================================================
# CLOSE A SESSION
# ACTIVE -> CLOSED
# =========================================================

def close_session(
    db: Session,
    session_id: str
) -> ProjectSession | None:

    session = get_session_by_id(
        db=db,
        session_id=session_id
    )

    if session is None:
        return None

    # Already closed
    if session.status == "CLOSED":
        return session

    # Failed sessions must remain FAILED
    if session.status == "FAILED":
        return session

    session.status = "CLOSED"

    session.closed_at = datetime.now(
        timezone.utc
    )

    db.commit()
    db.refresh(session)

    return session


# =========================================================
# MARK SESSION AS FAILED
# ACTIVE -> FAILED
# =========================================================

def mark_session_failed(
    db: Session,
    session_id: str
) -> ProjectSession | None:

    session = get_session_by_id(
        db=db,
        session_id=session_id
    )

    if session is None:
        return None

    # Never overwrite a properly closed session
    if session.status == "CLOSED":
        return session

    # Already failed
    if session.status == "FAILED":
        return session

    session.status = "FAILED"

    # Stores when this session stopped accepting work
    session.closed_at = datetime.now(
        timezone.utc
    )

    db.commit()
    db.refresh(session)

    return session


# =========================================================
# CHECK WHETHER SESSION IS ACTIVE
# =========================================================

def is_session_active(
    db: Session,
    session_id: str
) -> bool:

    session = get_session_by_id(
        db=db,
        session_id=session_id
    )

    if session is None:
        return False

    return session.status == "ACTIVE"