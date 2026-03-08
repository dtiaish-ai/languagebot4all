# 🌍 language4all

> A modern, open-source language learning platform — study German (and more languages soon) via a **web app** or **Telegram bot**, with unified user accounts across both channels.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com)
[![Aiogram](https://img.shields.io/badge/Aiogram-3.x-blue.svg)](https://aiogram.dev)

---

## ✨ Features

- 🔐 **Unified registration** — sign up once via the web or Telegram; both accounts are linked
- 🇩🇪 **German language lessons** — vocabulary, grammar drills, listening exercises
- 📊 **Progress tracking** — streaks, XP, level system
- 🤖 **Telegram Bot** — daily exercises, notifications, quick practice sessions
- 🌐 **Web Dashboard** — full lesson library, profile, statistics
- 🔌 **REST API** — fully documented, ready for future mobile apps

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                          language4all                               │
│                                                                     │
│   ┌──────────────┐        ┌──────────────────┐                     │
│   │  Web Frontend│        │   Telegram Bot   │                     │
│   │  (React/Vite)│        │   (Aiogram 3)    │                     │
│   └──────┬───────┘        └────────┬─────────┘                     │
│          │  HTTPS                  │  Webhook / Polling             │
│          ▼                         ▼                                │
│   ┌─────────────────────────────────────────┐                      │
│   │           FastAPI Backend               │                      │
│   │                                         │                      │
│   │  ┌──────────┐  ┌──────────┐  ┌───────┐ │                      │
│   │  │  Auth    │  │ Lessons  │  │ Users │ │                      │
│   │  │  Service │  │ Service  │  │Service│ │                      │
│   │  └──────────┘  └──────────┘  └───────┘ │                      │
│   │                                         │                      │
│   │  JWT Auth  │  OAuth2  │  Telegram Link  │                      │
│   └───────────────┬─────────────────────────┘                      │
│                   │                                                 │
│          ┌────────┴────────┐                                        │
│          │                 │                                        │
│   ┌──────▼──────┐  ┌───────▼──────┐                                │
│   │ PostgreSQL  │  │    Redis     │                                 │
│   │  (main DB)  │  │ (cache/sess) │                                 │
│   └─────────────┘  └─────────────┘                                 │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 🗂️ Project Structure

```
language4all/
├── backend/                  # FastAPI application
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/       # auth, users, lessons, progress
│   │   ├── core/             # config, security, dependencies
│   │   ├── db/
│   │   │   └── models/       # SQLAlchemy ORM models
│   │   ├── schemas/          # Pydantic request/response schemas
│   │   ├── services/         # business logic layer
│   │   └── main.py
│   ├── tests/
│   ├── requirements.txt
│   └── Dockerfile
│
├── bot/                      # Telegram Bot (Aiogram 3)
│   ├── handlers/             # message & callback handlers
│   ├── keyboards/            # inline & reply keyboards
│   ├── states/               # FSM state groups
│   ├── main.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/                 # React + Vite web app
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── styles/
│   │   └── utils/
│   ├── public/
│   └── package.json
│
├── docs/                     # additional documentation
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Node.js 18+
- Docker & Docker Compose (recommended)
- PostgreSQL 15+
- Redis 7+

### 1. Clone & configure

```bash
git clone https://github.com/your-username/language4all.git
cd language4all
cp .env.example .env
# Edit .env with your credentials
```

### 2. Run with Docker Compose

```bash
docker compose up --build
```

The services will be available at:
| Service | URL |
|---|---|
| Web App | http://localhost:5173 |
| API docs | http://localhost:8000/docs |
| API (ReDoc) | http://localhost:8000/redoc |

### 3. Run locally (development)

**Backend:**
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Bot:**
```bash
cd bot
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python main.py
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
```

---

## 🔑 Telegram Bot Registration Flow

Users can register/link their account directly in the bot:

1. Start the bot → `/start`
2. Bot prompts: **Register** or **Log in with existing account**
3. On Register: collect name + email → create account via API → send confirmation
4. Linked account unlocks full lesson access in both web and bot

---

## 📡 API Overview

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/register` | Register new user |
| POST | `/api/v1/auth/login` | Get JWT token |
| POST | `/api/v1/auth/telegram-link` | Link Telegram account |
| GET | `/api/v1/lessons` | List available lessons |
| GET | `/api/v1/lessons/{id}` | Get lesson content |
| POST | `/api/v1/progress` | Submit exercise result |
| GET | `/api/v1/users/me` | Get current user profile |

Full interactive docs: `http://localhost:8000/docs`

---

## 🗺️ Roadmap

- [x] Project scaffold & architecture
- [ ] User auth (JWT + Telegram linking)
- [ ] German lesson content (A1–B1)
- [ ] Telegram bot core flows
- [ ] Web dashboard UI
- [ ] Spaced repetition algorithm
- [ ] Spanish & French support
- [ ] Mobile app (React Native)

---

## 🤝 Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) and open an issue before submitting a large PR.

---

## 📄 License

MIT — see [LICENSE](LICENSE) for details.
