from database.connection import SessionLocal
from database.tables import AnalysisHistory


db = SessionLocal()

try:
    analyses = db.query(AnalysisHistory).all()

    print(f"Total saved analyses: {len(analyses)}")
    print()

    for analysis in analyses:
        print("------------------------------")
        print("ID:", analysis.id)
        print("Project Name:", analysis.project_name)
        print("Project Idea:", analysis.project_idea)
        print("Created At:", analysis.created_at)

finally:
    db.close()