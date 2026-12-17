# Poultry Farm Egg Production Tracker

A lightweight REST API and browser interface built to replace manual WhatsApp tracking for a poultry farm in Kiambu. It allows farm managers to log daily egg counts per shed via a live web form and calculates a cumulative running total without page reloads.

## Endpoints & Interface
- `GET /` — Serves the HTML/JavaScript (`fetch()`) web form and live records table.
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
3. Open `http://localhost:8000` in your browser.

---

## Commercial Pricing Proposal (Poultry Farm Deployment)

To deploy this as a production-ready tool for a commercial poultry farmer (adding a persistent database, authentication, and automated reports):

### 1. One-Time Build & Deployment Fee: **KES 35,000 (~$270 USD)**
- **Scope:** Cloud database setup (PostgreSQL/SQLite), mobile-friendly form/dashboard, automated weekly summary reports, cloud deployment, and staff onboarding.

### 2. Monthly Maintenance & Hosting Fee: **KES 3,500 / month (~$27 USD)**
- **Scope:** Cloud server and database hosting, automated daily backups, uptime monitoring, SSL renewal, and ongoing support.

---

## Target Small Businesses in Kenya & Price Points

A lightweight daily-logging and running-total web tool like this fits Kenyan SMEs that currently track repetitive daily output or stock manually on paper notebooks or WhatsApp messages:

1. **Smallholder & Medium Dairy Farms / Milk Collection Centers (e.g., Kiambu, Nakuru, Eldoret)**
   - **Use Case:** Logging morning and evening milk yields (in liters) per cow or per farmer cooperative member with instant daily/monthly totals.
   - **Price Point:** **KES 25,000 – KES 40,000** one-time setup + **KES 2,500 – KES 3,500/month** hosting & support.

2. **Posho Mills, Agro-Vets & Animal Feed Retailers**
   - **Use Case:** Recording daily bags milled or daily sack sales across multiple store branches so owners can monitor totals remotely from their phones.
   - **Price Point:** **KES 20,000 – KES 35,000** one-time setup + **KES 2,000 – KES 3,000/month** maintenance.

3. **Brick-Making Yards, Sand/Ballast Suppliers & Hardware Depots**
   - **Use Case:** Tracking daily truckloads or blocks produced per crew/site to prevent inventory shrinkage and calculate weekly worker payouts.
   - **Price Point:** **KES 30,000 – KES 45,000** one-time setup + **KES 3,000 – KES 4,000/month** maintenance.

4. **Car Washes, Boda Boda Fleet Owners & Local Salons/Barbershops**
   - **Use Case:** Logging daily vehicles washed, rider remittances, or services rendered per attendant with live daily revenue/count totals.
   - **Price Point:** **KES 15,000 – KES 25,000** one-time setup + **KES 1,500 – KES 2,500/month** maintenance.
## Live Demo

[View Live Kiambu Poultry Egg Tracker](https://onrender.com)
