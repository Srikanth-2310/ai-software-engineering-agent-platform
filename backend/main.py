from concurrent.futures import ThreadPoolExecutor

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from authentication.auth_router import router as auth_router

from authentication.auth_router import (
    router as auth_router,
    get_current_user,
)

from models.request_models import (
    ProjectRequest,
    AnalyzeProjectRequest
)

from agents.requirement_agent import analyze_requirement
from agents.technology_agent import recommend_technology
from agents.architecture_agent import generate_architecture

from database.connection import Base, engine, get_db
from database import tables
from database.tables import User

from services.history_service import (
    save_analysis,
    get_all_analyses,
    get_analysis_by_id,
    get_analyses_by_session
)

from services.session_service import (
    create_session,
    get_session_by_id,
    get_all_sessions,
    close_session,
    mark_session_failed
)


# =========================================================
# CREATE DATABASE TABLES
# =========================================================

Base.metadata.create_all(bind=engine)


# =========================================================
# FASTAPI APPLICATION
# =========================================================

app = FastAPI(
    title="AI Software Engineering Agent Platform",
    version="1.0.0"
)


# =========================================================
# CORS CONFIGURATION
# =========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)


# =========================================================
# HOME ENDPOINT
# =========================================================

@app.get("/")
def home():
    return {
        "project": "AI Software Engineering Agent Platform",
        "status": "Running"
    }


# =========================================================
# ANALYZE PROJECT INSIDE AN ACTIVE SESSION
# =========================================================

@app.post("/analyze")
def analyze(
    request: AnalyzeProjectRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # -----------------------------------------------------
    # STEP 1: FIND THE PROJECT SESSION
    # -----------------------------------------------------

    project_session = get_session_by_id(
        db=db,
        session_id=request.session_id
    )

    if project_session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )


    # -----------------------------------------------------
    # STEP 2: ALLOW WORK ONLY INSIDE ACTIVE SESSION
    # -----------------------------------------------------

    if project_session.status != "ACTIVE":

        if project_session.status == "FAILED":
            raise HTTPException(
                status_code=409,
                detail=(
                    "Session has failed and cannot "
                    "accept new analysis."
                )
            )

        raise HTTPException(
            status_code=409,
            detail=(
                "Session is closed. "
                "Create a new session before analyzing."
            )
        )


    # -----------------------------------------------------
    # STEP 3: PROTECT PROJECT ISOLATION
    # -----------------------------------------------------

    if (
        request.idea.strip()
        != project_session.project_idea.strip()
    ):
        raise HTTPException(
            status_code=409,
            detail=(
                "Project idea does not match "
                "the selected session."
            )
        )


    # -----------------------------------------------------
    # STEP 4: RUN ALL THREE AI AGENTS
    # FAILURE -> MARK SESSION AS FAILED
    # -----------------------------------------------------

    try:
        with ThreadPoolExecutor(
            max_workers=3
        ) as executor:

            requirement_future = executor.submit(
                analyze_requirement,
                request.idea
            )

            technology_future = executor.submit(
                recommend_technology,
                request.idea
            )

            architecture_future = executor.submit(
                generate_architecture,
                request.idea
            )

            requirement_result = (
                requirement_future.result()
            )

            technology_result = (
                technology_future.result()
            )

            architecture_result = (
                architecture_future.result()
            )

    except Exception as exc:
        print(
            f"AI agent execution failed: {exc}"
        )

        # Make sure SQLAlchemy session is usable
        # before writing FAILED state.
        db.rollback()

        try:
            mark_session_failed(
                db=db,
                session_id=request.session_id
            )
        except Exception as status_exc:
            db.rollback()

            print(
                "Failed to update session status "
                f"to FAILED: {status_exc}"
            )

        raise HTTPException(
            status_code=500,
            detail=(
                "AI analysis failed. "
                "The project session has been "
                "marked as FAILED."
            )
        )


    # -----------------------------------------------------
    # STEP 5: CONVERT AGENT RESULTS
    # FAILURE -> MARK SESSION AS FAILED
    # -----------------------------------------------------

    try:
        requirements_data = (
            requirement_result.model_dump()
        )

        technology_data = (
            technology_result.model_dump()
        )

        architecture_data = (
            architecture_result.model_dump()
        )

    except Exception as exc:
        print(
            f"Agent response conversion failed: {exc}"
        )

        db.rollback()

        try:
            mark_session_failed(
                db=db,
                session_id=request.session_id
            )
        except Exception as status_exc:
            db.rollback()

            print(
                "Failed to update session status "
                f"to FAILED: {status_exc}"
            )

        raise HTTPException(
            status_code=500,
            detail=(
                "AI agents returned an invalid response. "
                "The project session has been "
                "marked as FAILED."
            )
        )


    # -----------------------------------------------------
    # STEP 6: SAVE ANALYSIS
    # DATABASE FAILURE -> ROLLBACK -> FAILED
    # -----------------------------------------------------

    try:
        saved_analysis = save_analysis(
            db=db,
            user_id=current_user.id,
            session_id=project_session.session_id,
            project_idea=request.idea,
            requirements=requirements_data,
            technology_stack=technology_data,
            architecture=architecture_data
        )

    except Exception as exc:
        print(
            f"Saving analysis failed: {exc}"
        )

        # Critical:
        # clear failed database transaction first
        db.rollback()

        try:
            mark_session_failed(
                db=db,
                session_id=request.session_id
            )
        except Exception as status_exc:
            db.rollback()

            print(
                "Failed to update session status "
                f"to FAILED: {status_exc}"
            )

        raise HTTPException(
            status_code=500,
            detail=(
                "Analysis was generated but could not "
                "be saved. The project session has "
                "been marked as FAILED."
            )
        )


    # -----------------------------------------------------
    # STEP 7: RETURN SUCCESSFUL BLUEPRINT
    # -----------------------------------------------------

    return {
        "analysis_id": saved_analysis.id,
        "session_id": project_session.session_id,
        "requirements": requirements_data,
        "technology_stack": technology_data,
        "architecture": architecture_data
    }


# =========================================================
# GET ALL ANALYSES
# =========================================================

@app.get("/analyses")
def get_analyses(
    # current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    analyses = get_all_analyses(db)

    return [
        {
            "id": analysis.id,
            "session_id": analysis.session_id,
            "project_name": analysis.project_name,
            "project_idea": analysis.project_idea,
            "created_at": analysis.created_at
        }
        for analysis in analyses
    ]


# =========================================================
# GET ANALYSIS BY INTERNAL DATABASE ID
# =========================================================

@app.get("/analyses/{analysis_id}")
def get_analysis(
    analysis_id: int,
    db: Session = Depends(get_db)
):
    analysis = get_analysis_by_id(
        db=db,
        analysis_id=analysis_id
    )

    if analysis is None:
        raise HTTPException(
            status_code=404,
            detail="Analysis not found"
        )

    return {
        "id": analysis.id,
        "session_id": analysis.session_id,
        "project_idea": analysis.project_idea,
        "project_name": analysis.project_name,
        "created_at": analysis.created_at,
        "requirements": analysis.requirements,
        "technology_stack": analysis.technology_stack,
        "architecture": analysis.architecture
    }


# =========================================================
# CREATE NEW PROJECT SESSION
# =========================================================

@app.post("/sessions")
def start_project_session(
    request: ProjectRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    project_session = create_session(
        db=db,
        user_id=current_user.id,
        project_idea=request.idea
    )

    return {
        "id": project_session.id,
        "session_id": project_session.session_id,
        "project_idea": project_session.project_idea,
        "status": project_session.status,
        "created_at": project_session.created_at,
        "closed_at": project_session.closed_at
    }


# =========================================================
# GET ALL PROJECT SESSIONS
# =========================================================

@app.get("/sessions")
def list_project_sessions(
    db: Session = Depends(get_db)
):
    sessions = get_all_sessions(db)

    return [
        {
            "id": project_session.id,
            "session_id": project_session.session_id,
            "project_idea": project_session.project_idea,
            "status": project_session.status,
            "created_at": project_session.created_at,
            "closed_at": project_session.closed_at
        }
        for project_session in sessions
    ]


# =========================================================
# GET PROJECT SESSION BY SESSION ID
# =========================================================

@app.get("/sessions/{session_id}")
def get_project_session(
    session_id: str,
    db: Session = Depends(get_db)
):
    project_session = get_session_by_id(
        db=db,
        session_id=session_id
    )

    if project_session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    return {
        "id": project_session.id,
        "session_id": project_session.session_id,
        "project_idea": project_session.project_idea,
        "status": project_session.status,
        "created_at": project_session.created_at,
        "closed_at": project_session.closed_at
    }


# =========================================================
# GET ALL ANALYSES FOR ONE SESSION
# =========================================================

@app.get("/sessions/{session_id}/analyses")
def get_session_analyses(
    session_id: str,
    db: Session = Depends(get_db)
):
    project_session = get_session_by_id(
        db=db,
        session_id=session_id
    )

    if project_session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    analyses = get_analyses_by_session(
        db=db,
        session_id=session_id
    )

    return {
        "session_id": project_session.session_id,
        "project_idea": project_session.project_idea,
        "status": project_session.status,
        "analyses": [
            {
                "id": analysis.id,
                "session_id": analysis.session_id,
                "project_name": analysis.project_name,
                "project_idea": analysis.project_idea,
                "created_at": analysis.created_at
            }
            for analysis in analyses
        ]
    }


# =========================================================
# CLOSE PROJECT SESSION
# =========================================================

@app.post("/sessions/{session_id}/close")
def close_project_session(
    session_id: str,
    db: Session = Depends(get_db)
):
    project_session = close_session(
        db=db,
        session_id=session_id
    )

    if project_session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found"
        )

    # Important:
    # close_session() preserves FAILED status.
    if project_session.status == "FAILED":
        return {
            "message": (
                "Session is FAILED and cannot "
                "be converted to CLOSED."
            ),
            "id": project_session.id,
            "session_id": project_session.session_id,
            "project_idea": project_session.project_idea,
            "status": project_session.status,
            "created_at": project_session.created_at,
            "closed_at": project_session.closed_at
        }

    return {
        "message": "Session closed successfully",
        "id": project_session.id,
        "session_id": project_session.session_id,
        "project_idea": project_session.project_idea,
        "status": project_session.status,
        "created_at": project_session.created_at,
        "closed_at": project_session.closed_at
    }