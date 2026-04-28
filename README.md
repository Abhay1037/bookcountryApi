# Book Country API

A secured REST API built with Flask that manages book records and enriches them using an external country API.

Overview:

This project demonstrates **service-to-service integration** by combining:

-Local data (Book records)
-External API (Country information)

When a book is requested, the API fetches additional country details dynamically and returns an **enriched response**.

## Features
- CRUD operations
- API Key Security
- External API Integration

## Run Project
```bash
pip install flask requests
python app.py
