# 📝 Flask Todo REST API

A clean, production-ready REST API built with Flask, SQLAlchemy, and SQLite. Features full CRUD operations, filtering, statistics, Swagger UI docs, and Docker support.

## 🚀 Features

- ✅ Full CRUD for todos
- 🔍 Filter by `completed` status and `priority`
- 📊 Stats endpoint (total, completed, by priority)
- 📖 Auto-generated Swagger UI docs at `/apidocs`
- 🐳 Docker & Docker Compose ready
- 🧪 Unit tests with pytest

## 🛠️ Tech Stack

`Python` `Flask` `SQLAlchemy` `SQLite` `Flasgger` `Docker` `pytest`

## ⚡ Quick Start

### Local

```bash
git clone https://github.com/eyildirim61/flask-todo-api
cd flask-todo-api

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
python run.py
```

### Docker

```bash
docker-compose up --build
```

API runs at `http://localhost:5000`
Swagger docs at `http://localhost:5000/apidocs`

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/todos` | Get all todos (supports `?completed=true&priority=high`) |
| GET | `/api/todos/<id>` | Get single todo |
| POST | `/api/todos` | Create todo |
| PUT | `/api/todos/<id>` | Update todo |
| DELETE | `/api/todos/<id>` | Delete todo |
| GET | `/api/todos/stats` | Get statistics |

## 📦 Example Request

```bash
# Create a todo
curl -X POST http://localhost:5000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Study Flask", "priority": "high"}'

# Get only high priority pending todos
curl "http://localhost:5000/api/todos?completed=false&priority=high"
```

## 🧪 Run Tests

```bash
pip install pytest
pytest tests/
```

## 📁 Project Structure

```
flask-todo-api/
├── app/
│   ├── __init__.py    # App factory
│   ├── models.py      # SQLAlchemy models
│   └── routes.py      # API routes + Swagger docs
├── tests/
│   └── test_todos.py
├── run.py
├── requirements.txt
├── Dockerfile
└── docker-compose.yml
```
# flask-todo-api
