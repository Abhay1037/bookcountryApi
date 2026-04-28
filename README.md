# Book Country API

A secured REST API built with Flask that manages book records and enriches them using an external country API.

#Overview:

This project demonstrates **service-to-service integration** by combining:

-Local data (Book records)
-External API (Country information)

When a book is requested, the API fetches additional country details dynamically and returns an **enriched response**.

## Features
- CRUD operations
- API Key Security
- External API Integration

---

## API Endpoints

| Method | Endpoint | Description |
|--------|---------|------------|
| GET | `/books` | Get all books |
| GET | `/books/{id}` | Get book with country details |
| POST | `/books` | Add new book |
| PUT | `/books/{id}` | Update book |
| DELETE | `/books/{id}` | Delete book |

---

## 🔐 Authentication

All endpoints require an API Key in headers:
X-API-Key: book_api_123


## Run Project
```bash
pip install flask requests
python app.py
