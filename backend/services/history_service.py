from sqlalchemy.orm import Session

from database.tables import AnalysisHistory


# =========================================================
# SAVE ANALYSIS
# Stores completed AI blueprint under a project session
# =========================================================

def save_analysis(
    db: Session,
    user_id: int,
    project_idea: str,
    requirements: dict,
    technology_stack: dict,
    architecture: dict,
    database: dict,
    ui: dict,
    frontend: dict,
    backend: dict,
    api: dict,
    testing: dict,
    security: dict,
    devops: dict,
    
    session_id: str | None = None
) -> AnalysisHistory:

    analysis = AnalysisHistory(

        user_id=user_id,

        # Link this analysis to its project session
        session_id=session_id,

        project_idea=project_idea,

        project_name=requirements.get(
            "project_name",
            "Untitled Project"
        ),

        requirements=requirements,
        technology_stack=technology_stack,
        architecture=architecture,
        database=database,
        api=api,
        ui=ui,
        frontend=frontend,
        backend=backend,
        testing=testing,
        security=security,
        devops=devops,
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return analysis


# =========================================================
# GET ALL ANALYSES FOR A SPECIFIC USER
# =========================================================

def get_user_analyses(
    db: Session,
    user_id: int
) -> list[AnalysisHistory]:

    return (
        db.query(AnalysisHistory)
        .filter(
            AnalysisHistory.user_id == user_id
        )
        .order_by(
            AnalysisHistory.created_at.desc()
        )
        .all()
    )

# =========================================================
# GET ANALYSIS BY INTERNAL DATABASE ID
# Keeps existing detail endpoint working
# =========================================================

def get_analysis_by_id(
    db: Session,
    analysis_id: int
) -> AnalysisHistory | None:

    return (
        db.query(AnalysisHistory)
        .filter(
            AnalysisHistory.id == analysis_id
        )
        .first()
    )


# =========================================================
# GET ALL ANALYSES BELONGING TO ONE SESSION
# New session-isolation functionality
# =========================================================

def get_analyses_by_session(
    db: Session,
    session_id: str
) -> list[AnalysisHistory]:

    return (
        db.query(AnalysisHistory)
        .filter(
            AnalysisHistory.session_id == session_id
        )
        .order_by(
            AnalysisHistory.created_at.desc()
        )
        .all()
    )

# =========================================================
# DELETE ANALYSIS
# =========================================================

def delete_analysis(
    db: Session,
    analysis: AnalysisHistory
):

    db.delete(analysis)
    db.commit()