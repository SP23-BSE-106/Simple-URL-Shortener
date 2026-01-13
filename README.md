# Simple URL Shortener

A Flask-based URL shortener that generates short codes for long URLs and redirects them.

## Features

- API endpoint to shorten URLs
- Database storage with SQLite
- Redirect functionality
- Basic web frontend

## Setup

1. Install Python dependencies:
   ```
   pip install -r requirements.txt
   ```

2. Run the application:
   ```
   python app.py
   ```

3. Open your browser to `http://localhost:5000`

## API Usage

### Shorten URL (POST)
- Endpoint: `/shorten`
- Method: POST
- Body (JSON): `{"url": "https://example.com/long-url"}`
- Response: `{"short_url": "http://localhost:5000/abc123"}`

### Redirect (GET)
- Endpoint: `/<short_code>`
- Example: `http://localhost:5000/abc123` redirects to the original URL

## Frontend

Visit the root URL to use the web interface for shortening URLs.