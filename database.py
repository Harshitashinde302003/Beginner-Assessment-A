from sqlalchemy import create_engine

DATABASE_URL = "postgresql://postgres:newpassword123@localhost:5432/beginner_assessment"

engine = create_engine(DATABASE_URL)