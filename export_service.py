import os
from datetime import datetime
import pandas as pd
from ..models import TakeoffItem, Project
from ..config.settings import settings

def _df_for_project(db, project_id: int):
    items = db.query(TakeoffItem).filter(TakeoffItem.project_id==project_id).all()
    rows = []
    for i in items:
        final_qty = i.quantity * (1 + (i.waste_factor or 0)/100.0)
        rows.append({
            "Trade": i.trade,
            "Item": i.item,
            "Quantity": i.quantity,
            "Unit": i.unit,
            "Waste %": i.waste_factor or 0,
            "Final Qty": round(final_qty, 3),
            "Notes": i.notes or ""
        })
    return pd.DataFrame(rows)

def export_takeoff_excel(db, project_id: int):
    df = _df_for_project(db, project_id)
    os.makedirs(settings.EXPORT_DIR, exist_ok=True)
    ts = datetime.utcnow().strftime("%Y-%m-%d")
    filename = f"Project_{project_id}_TakeOff_{ts}.xlsx"
    path = os.path.join(settings.EXPORT_DIR, filename)
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="TakeOff")
    return path

def export_takeoff_pdf(db, project_id: int):
    # Minimal branded PDF via reportlab
    from reportlab.lib.pagesizes import LETTER
    from reportlab.pdfgen import canvas
    from reportlab.platypus import Table, TableStyle, SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet

    os.makedirs(settings.EXPORT_DIR, exist_ok=True)
    ts = datetime.utcnow().strftime("%Y-%m-%d")
    filename = f"Project_{project_id}_TakeOff_{ts}.pdf"
    path = os.path.join(settings.EXPORT_DIR, filename)

    df = _df_for_project(db, project_id)
    data = [list(df.columns)] + df.values.tolist()

    doc = SimpleDocTemplate(path, pagesize=LETTER)
    styles = getSampleStyleSheet()
    story = []

    title = Paragraph(f"<b>{settings.COMPANY_NAME} — Take-Off Report</b>", styles["Title"])
    story.append(title)
    story.append(Paragraph(f"Project ID: {project_id} — Date: {ts}", styles["Normal"]))
    story.append(Spacer(1, 12))

    table = Table(data, repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), colors.lightgrey),
        ("GRID", (0,0), (-1,-1), 0.25, colors.grey),
        ("FONTNAME", (0,0), (-1,0), "Helvetica-Bold"),
        ("ALIGN", (2,1), (2,-1), "RIGHT"),
        ("ALIGN", (4,1), (4,-1), "RIGHT"),
        ("ALIGN", (5,1), (5,-1), "RIGHT"),
    ]))
    story.append(table)
    doc.build(story)
    return path
