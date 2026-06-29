# 📈 Spatial Surge Pricing Engine Pipeline 🚀

[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com/)
[![Redis](https://img.shields.io/badge/redis-%23DD0031.svg?style=for-the-badge&logo=redis&logoColor=white)](https://redis.io/)
[![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)

An enterprise-grade, asynchronous marketplace balancing engine built from scratch. It calculates hyper-localized, real-time dynamic pricing surge matrices under **<1ms execution constraints** using spatial telemetry tracking across active transit hubs in **Bhubaneswar, Odisha**.

---

---

## 🏗️ Core System Architecture

The engine splits incoming application traffic into two distinct data pipelines to completely isolate high-frequency network operations from slow disk input/output (I/O) bottlenecks.

### ⚡ The Fast Path (In-Memory Telemetry & Computation)
* **High-Frequency Ingestion:** Driver spatial telemetry telemetry (`POST /drivers/location`) and user pricing searches (`POST /rides/quote`) hit the asynchronous **FastAPI** gateway layer.
* **Geospatial Indexing:** Telemetry tracking routes bypass traditional database queries completely, writing live coordinates directly into an in-memory **Redis** cache via structural `GEOADD` and `GEORADIUS` lookup sets.
* **Hyper-Localized Geofencing:** Incoming GPS markers are immediately mapped to physical urban hubs inside **Bhubaneswar (Khandagiri, Patia, Vani Vihar)** to calculate immediate local supply-demand constraints.
* **Algorithmic Surge Engine:** Evaluates micro-market constraints inside a rolling 60-second window, scaling ride multipliers smoothly up to a maximum safety ceiling of **$3.50\times$** base values.

### 💾 The Slow Path (Write-Behind Persistence Layer)
* **Thread Isolation:** When a user confirms a booking (`POST /rides/book`), the primary request-response thread is immediately released to keep user latency under **1ms**.
* **Asynchronous Workers:** The settled transaction event is instantly offloaded onto a decoupled, non-blocking **FastAPI Background Task** worker.
* **Cold Storage Ledger:** The worker processes the queue out-of-band, permanently saving the transaction log down into the **SQLite Relational Storage** filing cabinet using **SQLAlchemy** to build an immutable historical ledger.

---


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
