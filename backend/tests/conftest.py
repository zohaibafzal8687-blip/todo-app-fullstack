import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from backend.main import app, get_db
from backend.database import Base, engine
from backend.models import User, Todo
from backend.security import pwd_context

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine_test = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal_test = sessionmaker(autocommit=False, autoflush=False, bind=engine_test)

Base.metadata.create_all(bind=engine_test)

@pytest.fixture(scope="module")
def app():
    return app

@pytest.fixture(scope="module")
def client(app):
    with TestClient(app) as client:
        yield client

@pytest.fixture(scope="module")
def db_session(client):
    db = SessionLocal_test()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture(scope="module")
def test_user(db_session):
    hashed_password = pwd_context.hash("password123")
    user = User(email="test@example.com", hashed_password=hashed_password)
    db_session.add(user)
    db_session.commit()
    yield user
    db_session.delete(user)
    db_session.commit()
