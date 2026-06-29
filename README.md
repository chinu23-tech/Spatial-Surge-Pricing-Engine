# 📈 Spatial Surge Pricing Engine Pipeline 🚀

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com/)
[![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)

An enterprise-grade, asynchronous marketplace balancing engine built from scratch. It calculates hyper-localized, real-time dynamic pricing surge matrices under **<1ms execution constraints** using spatial telemetry tracking across active transit hubs in **Bhubaneswar, Odisha**.

---

## 🏗️ High-Level System Architecture

📲 Supply/Demand Inputs (Drivers & Riders)
│
▼
┌───────────────────┐
│      FastAPI      │ ◄── [Processes Routing Requests]
└─────────┬─────────┘
│
┌────────┴────────┐
▼                 ▼
┌─────────────┐   ┌─────────────┐
│ Redis Cache │   │ Async Tasks │ ◄── [Decouples Main Thread]
└──────┬──────┘   └──────┬──────┘
│                 │
▼                 ▼
[Spatial Grid]    [SQL Database]
(In-Memory Lat)   (Cold Storage Ledger)


1. **The Fast Path (Caching & Computation):** High-frequency driver positions (`POST /drivers/location`) and rider queries (`POST /rides/quote`) are ingested instantly via **FastAPI** and stored using in-memory **Redis Geospatial Indexes** (`GEOADD`/`GEORADIUS`).
2. **The Algorithmic Core:** Locations are hashed into geofenced zones representing real landmarks (**Khandagiri, Patia, Vani Vihar**). The engine evaluates local market imbalances and scales price multipliers up to a **3.5x guardrail ceiling** during severe shortages.
3. **The Slow Path (Write-Behind Persistence):** Booked rides (`POST /rides/book`) bypass synchronous disk delays. The application dispatches transactions to an **Asynchronous Background Task** that safely registers data rows inside the **SQLite Relational Ledger** out-of-band.

---

## 🛠️ Tech Stack & Microservices
* **Backend Framework:** Python 3.10+ | FastAPI | Uvicorn (ASGI)
* **Real-Time State Store:** Redis (Geospatial Arrays)
* **Persistence Tier:** SQLite / PostgreSQL via SQLAlchemy ORM
* **Concurreny Stress Pipeline:** HTTPX Asynchronous Client

---

## ⚡ Quick Start & Local Setup

### 1️⃣ Clone Environment & Lock Dependencies
```bash
# Set up a virtual environment
python3 -m venv venv

# Activate environment (Windows CMD)
venv\Scripts\activate

# Install performance dependencies
pip install fastapi uvicorn redis httpx sqlalchemy
