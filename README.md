# Poultry Farm Egg Production API

A lightweight REST API built with FastAPI to replace manual WhatsApp tracking for a three-shed poultry farm in Kiambu. It logs daily egg counts per shed and calculates a cumulative running total.

## Endpoints
- `POST /api/eggs` — Log a daily record (`shed_name`, `record_date`, `count`).
- `GET /api/eggs` — Retrieve all logged records and the running total.

## How to Run Locally
1. Install dependencies:
   ```bash
   pip install fastapi uvicorn
   ```
2. Start the server:
   ```bash
   uvicorn rest:app --reload
   ```

---

## Commercial Pricing Proposal

To deploy this as a production-ready tool for a commercial poultry farmer (including a persistent database so data isn't lost on restarts, basic authentication, and a simple mobile-friendly web form or WhatsApp integration):

### 1. One-Time Build & Deployment Fee: **KES 35,000 (~$270 USD)**
- **What's Included:** Setting up a cloud database (PostgreSQL/SQLite), building a simple mobile input form/dashboard, configuring automated weekly summary reports, deploying to a cloud server, and onboarding/training the farm staff.

### 2. Monthly Maintenance & Hosting Fee: **KES 3,500 / month (~$27 USD)**
- **What's Included:** Cloud server and database hosting, automated daily database backups, 24/7 uptime monitoring, SSL security renewal, and ongoing technical support.
