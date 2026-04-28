from flask import Flask, request, jsonify
import requests
from functools import wraps

app = Flask(__name__)

API_KEY = "book_api_123"
COUNTRY_API = "https://restcountries.com/v3.1/name/{}"

books = {
    "B001": {
        "title": "Atomic Habits",
        "author": "James Clear",
        "country": "United States"
    },
    "B002": {
        "title": "Wings of Fire",
        "author": "A.P.J. Abdul Kalam",
        "country": "India"
    },
    "B003": {
        "title": "Norwegian Wood",
        "author": "Haruki Murakami",
        "country": "Japan"
    },
    "B004": {
        "title": "The White Tiger",
        "author": "Aravind Adiga",
        "country": "India"
    },
    "B005": {
        "title": "Train to Pakistan",
        "author": "Khushwant Singh",
        "country": "India"
    },
    "B006": {
        "title": "The Guide",
        "author": "R.K. Narayan",
        "country": "India"
    },
    "B007": {
        "title": "Godan",
        "author": "Munshi Premchand",
        "country": "India"
    },
    "B008": {
        "title": "Ignited Minds",
        "author": "A.P.J. Abdul Kalam",
        "country": "India"
    }
}

def require_api_key(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        key = request.headers.get("X-API-Key")

        if key != API_KEY:
            return jsonify({
                "status": "fail",
                "message": "Unauthorized: Invalid API Key"
            }), 401

        return func(*args, **kwargs)
    return wrapper

def get_country_info(country_name):
    try:
        response = requests.get(
            COUNTRY_API.format(country_name.lower()),
            timeout=5
        )

        if response.status_code == 200:
            data = response.json()[0]

            currencies = data.get("currencies", {})
            currency = list(currencies.keys())[0] if currencies else "N/A"

            return {
                "capital": data.get("capital", ["N/A"])[0],
                "population": data.get("population", 0),
                "currency": currency,
                "flag": data.get("flag", "N/A")
            }

    except Exception:
        pass

    return {
        "capital": "N/A",
        "population": 0,
        "currency": "N/A",
        "flag": "N/A"
    }

@app.route("/books", methods=["GET"])
@require_api_key
def get_books():
    return jsonify({
        "status": "success",
        "data": books
    }), 200

@app.route("/books/<book_id>", methods=["GET"])
@require_api_key
def get_book(book_id):
    book = books.get(book_id)

    if not book:
        return jsonify({
            "status": "fail",
            "message": "Book not found"
        }), 404

    country_details = get_country_info(book["country"])

    return jsonify({
        "status": "success",
        "data": {
            "id": book_id,
            **book,
            "country_details": country_details
        }
    }), 200

@app.route("/books", methods=["POST"])
@require_api_key
def add_book():
    data = request.get_json()

    book_id = data.get("id")
    title = data.get("title")
    author = data.get("author")
    country = data.get("country")

    if not book_id or not title or not author or not country:
        return jsonify({
            "status": "fail",
            "message": "id, title, author and country are required"
        }), 400

    if book_id in books:
        return jsonify({
            "status": "fail",
            "message": "Book ID already exists"
        }), 400

    books[book_id] = {
        "title": title,
        "author": author,
        "country": country
    }

    return jsonify({
        "status": "success",
        "message": "Book added successfully",
        "data": books[book_id]
    }), 201

@app.route("/books/<book_id>", methods=["PUT"])
@require_api_key
def update_book(book_id):
    book = books.get(book_id)

    if not book:
        return jsonify({
            "status": "fail",
            "message": "Book not found"
        }), 404

    data = request.get_json()

    books[book_id].update(data)

    return jsonify({
        "status": "success",
        "message": "Book updated successfully",
        "data": books[book_id]
    }), 200

@app.route("/books/<book_id>", methods=["DELETE"])
@require_api_key
def delete_book(book_id):
    if book_id not in books:
        return jsonify({
            "status": "fail",
            "message": "Book not found"
        }), 404

    del books[book_id]

    return jsonify({
        "status": "success",
        "message": f"{book_id} deleted successfully"
    }), 200

if __name__ == "__main__":
    print("Book Country API running at http://localhost:5000")
    app.run(debug=True, port=5000)