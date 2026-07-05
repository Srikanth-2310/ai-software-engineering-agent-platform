from concurrent.futures import ThreadPoolExecutor

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from models.request_models import ProjectRequest

from agents.requirement_agent import analyze_requirement
from agents.technology_agent import recommend_technology
from agents.architecture_agent import generate_architecture

from database.connection import Base, engine, get_db
from database import tables

from services.history_service import (
    save_analysis,
    get_all_analyses,
    get_analysis_by_id
)


# Create database tables if they do not already exist
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Software Engineering Agent Platform",
    version="1.0.0"
)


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


@app.get("/")
def home():
    return {
        "project": "AI Software Engineering Agent Platform",
        "status": "Running"
    }


@app.post("/analyze")
def analyze(
    request: ProjectRequest,
    db: Session = Depends(get_db)
):

    # Run all three AI agents concurrently
    with ThreadPoolExecutor(max_workers=3) as executor:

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

        requirement_result = requirement_future.result()
        technology_result = technology_future.result()
        architecture_result = architecture_future.result()

    # Convert Pydantic models into dictionaries
    requirements_data = requirement_result.model_dump()
    technology_data = technology_result.model_dump()
    architecture_data = architecture_result.model_dump()

    # Save successful analysis
    save_analysis(
        db=db,
        project_idea=request.idea,
        requirements=requirements_data,
        technology_stack=technology_data,
        architecture=architecture_data
    )

    # Return same API contract to frontend
    return {
        "requirements": requirements_data,
        "technology_stack": technology_data,
        "architecture": architecture_data
    }


@app.get("/analyses")
def get_analyses(
    db: Session = Depends(get_db)
):
    analyses = get_all_analyses(db)

    return [
        {
            "id": analysis.id,
            "project_name": analysis.project_name,
            "project_idea": analysis.project_idea,
            "created_at": analysis.created_at
        }
        for analysis in analyses
    ]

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
        "project_idea": analysis.project_idea,
        "project_name": analysis.project_name,
        "created_at": analysis.created_at,
        "requirements": analysis.requirements,
        "technology_stack": analysis.technology_stack,
        "architecture": analysis.architecture
    }