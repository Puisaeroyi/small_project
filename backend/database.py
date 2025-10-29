from sqlalchemy import create_engine, Column, Integer, String, DateTime, Boolean, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
import sys


def get_data_dir():
    """Get data directory path, works for dev and PyInstaller"""
    # Check for environment variable set by launcher
    if 'APP_DATA_DIR' in os.environ:
        return os.environ['APP_DATA_DIR']

    if getattr(sys, 'frozen', False):
        # Running as compiled executable - use exe directory
        exe_dir = os.path.dirname(sys.executable)
        return os.path.join(exe_dir, 'data')
    else:
        # Running in development
        return './data'


# Create data directory if it doesn't exist
data_dir = get_data_dir()
os.makedirs(data_dir, exist_ok=True)

# Database URL
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{os.path.join(data_dir, 'database.db')}")

# Create engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


class FormDraft(Base):
    """Model for storing form drafts"""
    __tablename__ = "form_drafts"

    id = Column(Integer, primary_key=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    form_data = Column(JSON)  # Store entire form as JSON
    is_submitted = Column(Boolean, default=False)


def init_db():
    """Initialize database - create all tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def save_draft(form_data: dict, db_session=None) -> int:
    """Save form draft to database"""
    should_close = False
    if db_session is None:
        db_session = SessionLocal()
        should_close = True

    try:
        draft = FormDraft(form_data=form_data)
        db_session.add(draft)
        db_session.commit()
        db_session.refresh(draft)
        return draft.id
    finally:
        if should_close:
            db_session.close()


def load_draft(draft_id: int, db_session=None) -> dict:
    """Load form draft from database"""
    should_close = False
    if db_session is None:
        db_session = SessionLocal()
        should_close = True

    try:
        draft = db_session.query(FormDraft).filter_by(id=draft_id).first()
        return draft.form_data if draft else None
    finally:
        if should_close:
            db_session.close()


def get_all_drafts(db_session=None) -> list:
    """Get all drafts from database"""
    should_close = False
    if db_session is None:
        db_session = SessionLocal()
        should_close = True

    try:
        drafts = db_session.query(FormDraft).order_by(FormDraft.created_at.desc()).all()
        return [{"id": d.id, "created_at": d.created_at, "updated_at": d.updated_at, "is_submitted": d.is_submitted} for d in drafts]
    finally:
        if should_close:
            db_session.close()
