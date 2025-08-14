from sqlalchemy.orm import Session
from .database import SessionLocal, init_db
from .models import Lead
from .services.scoring import heuristic_score

def run():
    init_db()
    db: Session = SessionLocal()
    data = [
        {"name": "Prime Estates", "industry": "Real Estate", "website": "https://primeestates.example", "location": "Miami, FL", "email": "info@prime.com", "employees": 25, "has_ads": True},
        {"name": "Bay Finance", "industry": "Finance", "website": "https://bayfin.example", "location": "Toronto, ON", "email": "contact@bayfin.com", "employees": 12},
        {"name": "HealthOne Clinic", "industry": "Healthcare", "website": "https://healthone.example", "location": "New York, NY", "email": "hello@healthone.com", "employees": 40},
    ]
    for x in data:
        score = heuristic_score(x)
        lead = Lead(name=x["name"], industry=x["industry"], website=x["website"], location=x["location"], email=x["email"], score=score, meta=x)
        db.add(lead)
    db.commit()
    print("Seeded demo leads.")

if __name__ == "__main__":
    run()
