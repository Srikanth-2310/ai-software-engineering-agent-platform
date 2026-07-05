from sqlalchemy.orm import Session

from database.tables import AnalysisHistory


def save_analysis(
    db: Session,
    project_idea: str,
    requirements: dict,
    technology_stack: dict,
    architecture: dict
) -> AnalysisHistory:

    analysis = AnalysisHistory(
        project_idea=project_idea,
        project_name=requirements.get(
            "project_name",
            "Untitled Project"
        ),
        requirements=requirements,
        technology_stack=technology_stack,
        architecture=architecture
    )

    db.add(analysis)
    db.commit()
    db.refresh(analysis)

    return analysis


def get_all_analyses(
    db: Session
):
    return (
        db.query(AnalysisHistory)
        .order_by(AnalysisHistory.created_at.desc())
        .all()
    )


def get_analysis_by_id(
    db: Session,
    analysis_id: int
):
    return (
        db.query(AnalysisHistory)
        .filter(AnalysisHistory.id == analysis_id)
        .first()
    )