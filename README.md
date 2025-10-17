# ShopZone - Django DRF E-Commerce Starter

Minimal Django + Django REST Framework e-commerce starter configured for local SQLite and Stripe Checkout integration.
Project includes:
- Product catalog (API)
- Cart endpoints (session-based)
- Checkout endpoint creating Stripe Checkout Session (requires STRIPE_SECRET_KEY)
- Webhook endpoint for `checkout.session.completed` events (requires STRIPE_WEBHOOK_SECRET)

How to run locally:
```bash
# create virtualenv and activate it
python -m venv venv
venv\Scripts\activate   # Windows
# or: source venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Add env vars in a `.env` file (see `.env.example`):
- SECRET_KEY
- STRIPE_SECRET_KEY
- STRIPE_WEBHOOK_SECRET

Note: This starter uses SQLite for simplicity. Replace DATABASES in settings.py for PostgreSQL in production.
