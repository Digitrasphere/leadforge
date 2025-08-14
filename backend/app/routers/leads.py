from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from ..deps import get_db, get_current_user, require_admin
from ..models import Lead
from ..schemas import LeadOut, LeadSeedIn

router = APIRouter()

@router.get("", response_model=List[LeadOut])
def list_leads(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
    q: Optional[str] = Query(default=None),
    min_score: float = Query(default=0.0)
):
    query = db.query(Lead).filter(Lead.score >= min_score)
    if q:
        like = f"%{q}%"
        query = query.filter((Lead.name.ilike(like)) | (Lead.industry.ilike(like)) | (Lead.location.ilike(like)))
    return query.order_by(Lead.score.desc()).limit(200).all()

@router.post("/seed")
def seed_leads(payload: LeadSeedIn, db: Session = Depends(get_db), admin=Depends(require_admin)):
    items = payload.items or []
    for x in items:
        lead = Lead(
            name=x.get("name"),
            industry=x.get("industry"),
            website=x.get("website"),
            location=x.get("location"),
            email=x.get("email"),
            phone=x.get("phone"),
            score=float(x.get("score", 0)),
            meta=x.get("meta", {}),
        )
        db.add(lead)
    db.commit()
    return {"inserted": len(items)}
