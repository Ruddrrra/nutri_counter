# 🥗 NutriTrack — Production Calorie Tracker

A production-grade nutrition tracking app: Flask + SQLAlchemy backend, React frontend. No auth required.

---

## 📁 Project Structure

```
nutritrack/
├── backend/
│   ├── app.py              # Flask app factory + entry point
│   ├── models.py           # SQLAlchemy models (FoodItem, FoodLog, DailyGoal)
│   ├── seed_data.py        # 30+ seeded foods
│   ├── requirements.txt
│   ├── .env.example
│   └── routes/
│       ├── food.py         # /api/food/*
│       ├── log.py          # /api/log/*
│       └── goals.py        # /api/goals/* + /api/goals/analytics
└── frontend/
    └── index.html          # React SPA (no build step needed)
```

---

## 🚀 Quick Start

### Backend

```bash
cd backend

# (Optional) create & activate virtual environment
python -m venv venv && source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Copy env file
cp .env.example .env

# Run (SQLite by default — no DB setup needed)
python app.py
# → http://localhost:5000
```

### Frontend

Open `frontend/index.html` in a browser. Or serve it:

```bash
cd frontend
python -m http.server 3000
# → http://localhost:3000
```

---

## 🔌 REST API

### Food
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/food/all` | All foods |
| GET | `/api/food/search?q=chicken&category=Protein` | Search |
| GET | `/api/food/categories` | All categories |
| POST | `/api/food/custom` | Add custom food |
| DELETE | `/api/food/<id>` | Remove food |

### Log
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/log/` | Add log entry |
| GET | `/api/log/?date=YYYY-MM-DD` | Get day's log |
| DELETE | `/api/log/<id>` | Remove entry |
| GET | `/api/log/history?days=14` | Aggregated history |

### Goals & Analytics
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/goals/` | Get goals |
| PUT | `/api/goals/` | Update goals |
| GET | `/api/goals/analytics` | Today's totals + insights + streak |

---

## 🐘 PostgreSQL (Production)

Set `DATABASE_URL` in `.env`:

```
DATABASE_URL=postgresql://user:pass@localhost/nutritrack
```

Create the DB:
```bash
psql -U postgres -c "CREATE DATABASE nutritrack;"
```

Then just run `python app.py` — tables and seed data are created automatically.

---

## ✨ Features

- **Dashboard** — calorie ring, macro bars, weekly chart, meal log, smart insights
- **Analytics** — 7/14/30 day history, compliance %, daily breakdown table
- **Food Database** — search & filter 30+ foods, add custom foods
- **Settings** — adjust daily goals (calories, protein, carbs, fat, fiber)
- **Streak tracking** — consecutive logged days
- **Dark UI** — DM Serif Display + Space Mono typography, lime accent
