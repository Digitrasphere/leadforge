# LeadForge – FastAPI Backend (MVP)

SaaS B2B de génération et scoring de leads, avec authentification JWT, abonnement Stripe, scraping Playwright et scoring heuristique.

## Démarrage rapide (Docker)
```bash
cp .env.example .env  # remplis tes secrets
docker compose up --build
# puis ouvre http://localhost:8000/docs
```

## Démarrage local (sans Docker)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # remplis tes secrets
playwright install chromium  # si tu utilises le scraping
uvicorn app.main:app --reload
```

## Endpoints clés
- `POST /auth/register` – création d’utilisateur
- `POST /auth/login` – obtention d’un JWT
- `GET /leads` – lister/filtrer les leads (auth requis)
- `POST /leads/seed` – insérer des leads de test (admin seulement)
- `POST /billing/checkout` – créer une session Stripe Checkout
- `POST /billing/webhook` – webhook Stripe (configurer `STRIPE_WEBHOOK_SECRET`)

## Migrations
Alembic est configuré. Pour créer la DB au démarrage sans Alembic, l’app crée les tables automatiquement.
