from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..services.security import get_db, require_role
from ..models import Project, User
from typing import Optional, List

router = APIRouter()

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None

@router.get("")
def list_projects(db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator","viewer"))):
    rows = db.query(Project).order_by(Project.created_at.desc()).all()
    return [{"id": p.id, "name": p.name, "description": p.description, "created_at": p.created_at.isoformat()} for p in rows]

@router.post("")
def create_project(payload: ProjectCreate, db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator"))):
    p = Project(name=payload.name, description=payload.description, created_by_id=user.id)
    db.add(p); db.commit(); db.refresh(p)
    return {"id": p.id, "name": p.name}
