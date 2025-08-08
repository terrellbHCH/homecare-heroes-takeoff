from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from ..services.security import get_db, require_role
from ..models import TakeoffItem, Project, User
from ..services.export_service import export_takeoff_excel, export_takeoff_pdf
from typing import Optional, List

router = APIRouter()

class TakeoffPayload(BaseModel):
    project_id: int
    trade: str
    item: str
    quantity: float
    unit: str = "EA"
    waste_factor: float = 0.0
    notes: Optional[str] = None

@router.get("/{project_id}")
def list_takeoffs(project_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator","viewer"))):
    rows = db.query(TakeoffItem).filter(TakeoffItem.project_id==project_id).all()
    return [{
        "id": r.id, "trade": r.trade, "item": r.item, "quantity": r.quantity, "unit": r.unit,
        "waste_factor": r.waste_factor, "notes": r.notes
    } for r in rows]

@router.post("")
def add_takeoff(payload: TakeoffPayload, db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator"))):
    if not db.query(Project).get(payload.project_id):
        raise HTTPException(status_code=404, detail="Project not found")
    t = TakeoffItem(project_id=payload.project_id, trade=payload.trade, item=payload.item,
                    quantity=payload.quantity, unit=payload.unit, waste_factor=payload.waste_factor,
                    notes=payload.notes, created_by_id=user.id)
    db.add(t); db.commit(); db.refresh(t)
    return {"id": t.id}

@router.post("/{project_id}/export/excel")
def export_excel(project_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator"))):
    path = export_takeoff_excel(db, project_id)
    return {"url": path}

@router.post("/{project_id}/export/pdf")
def export_pdf(project_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator"))):
    path = export_takeoff_pdf(db, project_id)
    return {"url": path}
