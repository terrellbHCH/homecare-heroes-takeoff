import os, uuid
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from ..services.security import get_db, require_role
from ..models import PlanFile, Project, User
from ..config.settings import settings

router = APIRouter()

@router.post("/{project_id}/upload")
async def upload_plan(project_id: int, f: UploadFile = File(...), db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator"))):
    project = db.query(Project).get(project_id)
    if not project:
        raise HTTPException(status_code=404, detail="Project not found")
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
    ext = os.path.splitext(f.filename)[1].lower()
    new_name = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(settings.UPLOAD_DIR, new_name)
    with open(path, "wb") as out:
        out.write(await f.read())
    pf = PlanFile(project_id=project_id, filename=f.filename, stored_path=path, content_type=f.content_type or "application/pdf", uploaded_by_id=user.id)
    db.add(pf); db.commit(); db.refresh(pf)
    return {"id": pf.id, "filename": pf.filename, "url": f"/files/raw/{pf.id}"}

@router.get("/raw/{file_id}")
def serve_plan(file_id: int, db: Session = Depends(get_db), user: User = Depends(require_role("admin","estimator","viewer"))):
    pf = db.query(PlanFile).get(file_id)
    if not pf:
        raise HTTPException(status_code=404, detail="Not found")
    # For MVP we serve from disk directly (Render should restrict publicly)
    from fastapi.responses import FileResponse
    return FileResponse(path=pf.stored_path, media_type=pf.content_type, filename=pf.filename)
