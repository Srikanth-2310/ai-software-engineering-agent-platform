# from concurrent.futures import ThreadPoolExecutor

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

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
from agents.database_agent import generate_database
from agents.api_agent import generate_api
from agents.ui_agent import generate_ui
from agents.frontend_agent import generate_frontend
from agents.backend_agent import generate_backend
from agents.testing_agent import generate_testing
from agents.security_agent import generate_security
from agents.devops_agent import generate_devops

from database.connection import Base, engine, get_db
from database import tables
from database.tables import User

from services.history_service import (
    save_analysis,
    get_user_analyses,
    get_analysis_by_id,
    get_analyses_by_session,
    delete_analysis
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
    # STEP 4: RUN ALL AI AGENTS
    # FAILURE -> MARK SESSION AS FAILED
    # -----------------------------------------------------

    try:

        requirement_result = analyze_requirement(
            request.idea
        )

        technology_result = recommend_technology(
            request.idea,
            requirement_result
        )

        architecture_result = generate_architecture(
            request.idea,
            requirement_result,
            technology_result
        )

        database_result = generate_database(
            request.idea,
            requirement_result,
            technology_result,
            architecture_result
        )

        api_result = generate_api(
            request.idea,
            requirement_result,
            technology_result,
            architecture_result,
            database_result
        )

        ui_result = generate_ui(
            request.idea,
            requirement_result,
            technology_result,
            architecture_result,
            api_result
        )

        frontend_result = generate_frontend(
            request.idea,
            requirement_result,
            technology_result,
            architecture_result,
            api_result,
            ui_result
        )

        backend_result = generate_backend(
            request.idea
        )

        testing_result = generate_testing(
            request.idea
        )

        security_result = generate_security(
            request.idea,
            requirement_result,
            technology_result,
            architecture_result,
            database_result,
            api_result,
            ui_result
        )

        devops_result = generate_devops(
            request.idea
        )

    except Exception as e:

        db.rollback()

        try:
            mark_session_failed(
                db=db,
                session_id=request.session_id
            )
        except Exception as status_exc:
            db.rollback()

            print(
                f"Failed to update session status to FAILED: "
                f"{status_exc}"
            )

        raise HTTPException(
            status_code=500,
            detail=(
                "AI analysis failed. "
                "The project session has been marked as FAILED."
            )
        )

    # STEP 5
    try:

        requirements_data = requirement_result.model_dump()
        technology_data = technology_result.model_dump()
        architecture_data = architecture_result.model_dump()
        database_data = database_result.model_dump()
        api_data = api_result.model_dump()
        ui_data = ui_result.model_dump()
        frontend_data = frontend_result.model_dump()
        backend_data = backend_result.model_dump()
        testing_data = testing_result.model_dump()
        security_data = security_result.model_dump()
        devops_data = devops_result.model_dump()

    except Exception as exc:

        db.rollback()

        try:
            mark_session_failed(
                db=db,
                session_id=request.session_id
            )
        except Exception:
            db.rollback()

        raise HTTPException(
            status_code=500,
            detail=(
                "AI agents returned an invalid response. "
                "The project session has been marked as FAILED."
            )
        )

    # STEP 6
    try:

        saved_analysis = save_analysis(
            db=db,
            user_id=current_user.id,
            session_id=project_session.session_id,
            project_idea=request.idea,
            requirements=requirements_data,
            technology_stack=technology_data,
            architecture=architecture_data,
            database=database_data,
            ui=ui_data,
            frontend=frontend_data,
            backend=backend_data,
            api=api_data,
            testing=testing_data,
            security=security_data,
            devops=devops_data
        )

    except Exception:

        db.rollback()

        try:
            mark_session_failed(
                db=db,
                session_id=request.session_id
            )
        except Exception:
            db.rollback()

        raise HTTPException(
            status_code=500,
            detail=(
                "Analysis was generated but could not be saved. "
                "The project session has been marked as FAILED."
            )
        )

    # STEP 7
    return {
        "analysis_id": saved_analysis.id,
        "session_id": project_session.session_id,
        "requirements": requirements_data,
        "technology_stack": technology_data,
        "architecture": architecture_data,
        "database": database_data,
        "ui": ui_data,
        "frontend": frontend_data,
        "backend": backend_data,
        "api": api_data,
        "testing": testing_data,
        "security": security_data,
        "devops": devops_data
    }
    # -----------------------------------------------------
    # ROLLBACK DATABASE SESSION
    # -----------------------------------------------------

    # db.rollback()

    # -----------------------------------------------------
    # MARK SESSION AS FAILED
    # -----------------------------------------------------

    # try:

    #     mark_session_failed(
    #         db=db,
    #         session_id=request.session_id
    #     )

    # except Exception as status_exc:

    #     db.rollback()

    #     print(
    #         "Failed to update session status "
    #         f"to FAILED: {status_exc}"
    #     )

    # # -----------------------------------------------------
    # # RETURN HTTP ERROR
    # # -----------------------------------------------------

    # raise HTTPException(
    #     status_code=500,
    #     detail=(
    #         "AI analysis failed. "
    #         "The project session has been "
    #         "marked as FAILED."
    #     )
    # )

    # =====================================================
    # STAGE 3 — REMAINING AGENTS
    # =====================================================

        # with ThreadPoolExecutor(
        #     max_workers=9
        # ) as executor:

            # architecture_future = executor.submit(
            #     generate_architecture,
            #     request.idea
            # )

            # database_future = executor.submit(
            #     generate_database,
            #     request.idea
            # )

            # api_future = executor.submit(
            #     generate_api,
            #     request.idea
            # )

            # ui_future = executor.submit(
            #     generate_ui,
            #     request.idea
            # )

            # frontend_future = executor.submit(
            #     generate_frontend,
            #     request.idea
            # )

            # backend_future = executor.submit(
            #     generate_backend,
            #     request.idea
            # )

            # testing_future = executor.submit(
            #     generate_testing,
            #     request.idea
            # )

            # security_future = executor.submit(
            #     generate_security,
            #     request.idea
            # )

            # devops_future = executor.submit(
            #     generate_devops,
            #     request.idea
            # )

            # ================================================
            # GET RESULTS
            # ================================================

            # architecture_result = (
            #     architecture_future.result()
            # )

            # database_result = (
            #     database_future.result()
            # )

            # api_result = (
            #     api_future.result()
            # )

            # ui_result = (
            #     ui_future.result()
            # )

            # frontend_result = (
            #     frontend_future.result()
            # )

            # backend_result = (
            #     backend_future.result()
            # )

    #         testing_result = (
    #             testing_future.result()
    #         )

    #         security_result = (
    #             security_future.result()
    #         )

    #         devops_result = (
    #             devops_future.result()
    #         )

    # except Exception as e:
    
    #     print(
    #         f"Agent execution failed: {str(e)}"
    #     )
    
    #     raise

        # Make sure SQLAlchemy session is usable
        # before writing FAILED state.
        # db.rollback()

        # try:
        #     mark_session_failed(
        #         db=db,
        #         session_id=request.session_id
        #     )
        # except Exception as status_exc:
        #     db.rollback()

        #     print(
        #         "Failed to update session status "
        #         f"to FAILED: {status_exc}"
        #     )

        # raise HTTPException(
        #     status_code=500,
        #     detail=(
        #         "AI analysis failed. "
        #         "The project session has been "
        #         "marked as FAILED."
        #     )
        # )


    # -----------------------------------------------------
    # STEP 5: CONVERT AGENT RESULTS
    # FAILURE -> MARK SESSION AS FAILED
    # -----------------------------------------------------

    # try:
    #     requirements_data = (
    #         requirement_result.model_dump()
    #     )

    #     technology_data = (
    #         technology_result.model_dump()
    #     )

    #     architecture_data = (
    #         architecture_result.model_dump()
    #     )

    #     database_data = (
    #         database_result.model_dump()
    #     )

    #     api_data = (
    #         api_result.model_dump()
    #     )

    #     ui_data = (
    #         ui_result.model_dump()
    #     )

    #     frontend_data = (
    #         frontend_result.model_dump()
    #     )

    #     backend_data = (
    #         backend_result.model_dump()
    #     )

    #     testing_data = (
    #         testing_result.model_dump()
    #     )

    #     security_data = (
    #         security_result.model_dump()
    #     )

    #     devops_data = (
    #         devops_result.model_dump()
    #     )

    # except Exception as exc:
    #     print(
    #         f"Agent response conversion failed: {exc}"
    #     )

    #     db.rollback()

    #     try:
    #         mark_session_failed(
    #             db=db,
    #             session_id=request.session_id
    #         )
    #     except Exception as status_exc:
    #         db.rollback()

    #         print(
    #             "Failed to update session status "
    #             f"to FAILED: {status_exc}"
    #         )

    #     raise HTTPException(
    #         status_code=500,
    #         detail=(
    #             "AI agents returned an invalid response. "
    #             "The project session has been "
    #             "marked as FAILED."
    #         )
    #     )


    # # -----------------------------------------------------
    # # STEP 6: SAVE ANALYSIS
    # # DATABASE FAILURE -> ROLLBACK -> FAILED
    # # -----------------------------------------------------

    # try:
    #     saved_analysis = save_analysis(
    #         db=db,
    #         user_id=current_user.id,
    #         session_id=project_session.session_id,
    #         project_idea=request.idea,
    #         requirements=requirements_data,
    #         technology_stack=technology_data,
    #         architecture=architecture_data,
    #         database=database_data,
    #         ui=ui_data,
    #         frontend=frontend_data,
    #         backend=backend_data,
    #         api=api_data,
    #         testing=testing_data,
    #         security=security_data,
    #         devops=devops_data,
            
    #     )

    # except Exception as exc:
    #     print(
    #         f"Saving analysis failed: {exc}"
    #     )

    #     # Critical:
    #     # clear failed database transaction first
    #     db.rollback()

    #     try:
    #         mark_session_failed(
    #             db=db,
    #             session_id=request.session_id
    #         )
    #     except Exception as status_exc:
    #         db.rollback()

    #         print(
    #             "Failed to update session status "
    #             f"to FAILED: {status_exc}"
    #         )

    #     raise HTTPException(
    #         status_code=500,
    #         detail=(
    #             "Analysis was generated but could not "
    #             "be saved. The project session has "
    #             "been marked as FAILED."
    #         )
    #     )


    # # -----------------------------------------------------
    # # STEP 7: RETURN SUCCESSFUL BLUEPRINT
    # # -----------------------------------------------------

    # return {
    # "analysis_id": saved_analysis.id,
    # "session_id": project_session.session_id,
    # "requirements": requirements_data,
    # "technology_stack": technology_data,
    # "architecture": architecture_data,
    # "database": database_data,
    # "ui": ui_data,
    # "frontend": frontend_data,
    # "backend": backend_data,
    # "api": api_data,
    # "testing": testing_data,
    # "security": security_data,
    # "devops": devops_data,
    
    # }


# =========================================================
# GET ALL ANALYSES
# =========================================================

@app.get("/analyses")
def get_analyses(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    analyses = get_user_analyses(
        db=db,
        user_id=current_user.id
    )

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
    
        # Agent outputs
        "requirements": analysis.requirements,
        "technology_stack": analysis.technology_stack,
        "architecture": analysis.architecture,
        "database": analysis.database,
        "api": analysis.api,
        "ui": analysis.ui,
        "frontend": analysis.frontend,
        "backend": analysis.backend,
        "testing": analysis.testing,
        "security": analysis.security,
        "devops": analysis.devops,
    }


# =========================================================
# DELETE ALL ANALYSES FOR CURRENT USER
# =========================================================

@app.delete("/analyses")
def remove_all_analyses(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    analyses = get_user_analyses(
        db=db,
        user_id=current_user.id
    )

    for analysis in analyses:
        delete_analysis(
            db=db,
            analysis=analysis
        )

    return {
        "message": "All analyses deleted successfully."
    }


# =========================================================
# DELETE ANALYSIS
# =========================================================

@app.delete("/analyses/{analysis_id}")
def remove_analysis(
    analysis_id: int,
    current_user: User = Depends(get_current_user),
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

    if analysis.user_id != current_user.id:
        raise HTTPException(
            status_code=403,
            detail="You are not allowed to delete this analysis."
        )

    delete_analysis(
        db=db,
        analysis=analysis
    )

    return {
        "message": "Analysis deleted successfully."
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