from database.connection import engine
from database.tables import User

User.__table__.create(bind=engine, checkfirst=True)

print("SUCCESS: users table created.")