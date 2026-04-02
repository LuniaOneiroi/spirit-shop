# Spirit Keeper Shop

A web application for browsing and applying to bond with mythical spirits.

## Project Structure

```
spirit-shop/
├── backend/
│   ├── app.py          # Flask API server
│   └── Dockerfile      # Backend container config
├── frontend/
│   ├── index.html      # Main shop page
│   ├── admin.html      # Admin console for managing applications
│   ├── ember.html      # Spirit detail page
│   └── nginx.conf      # Nginx reverse proxy config
├── data/               # SQLite database (persisted)
├── docker-compose.yml  # Multi-container orchestration
└── README.md
```

## Tech Stack

- **Frontend**: HTML, CSS, JavaScript (vanilla)
- **Backend**: Flask (Python)
- **Database**: SQLite
- **Reverse Proxy**: Nginx
- **Containerization**: Docker & Docker Compose

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/apply` | Submit spirit application |
| GET | `/applications` | List all applications |
| POST | `/update_status` | Approve/deny application |

### Apply Payload

```json
{
  "name": "string",
  "spirit": "ember|veil|thorn",
  "intent": "string",
  "risk_level": "low|medium|high"
}
```

### Applications Response

```json
[[id, name, spirit, intent, risk_level, status], ...]
```

## Database Schema

```sql
CREATE TABLE applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    spirit TEXT,
    intent TEXT,
    risk_level TEXT,
    status TEXT DEFAULT 'pending'
);
```

## Running the Application

### Start all services
```bash
docker compose up --build -d
```

### Stop all services
```bash
docker compose down
```

### Restart services
```bash
docker compose restart
```

### View logs
```bash
docker compose logs
docker compose logs backend
docker compose logs frontend
```

## URLs

- **Shop**: http://localhost:8080
- **Admin Panel**: http://localhost:8080/admin.html
- **Backend API**: http://localhost:5001

## Features

### Shop Page (index.html)
- Browse available spirits
- Fill out application form with name, intent, and risk level
- Submit application to backend API
- Fields clear automatically after successful submission

### Admin Console (admin.html)
- View all applications
- Approve or deny applications
- See applicant name, spirit choice, intent, risk level, and status

### Spirit Detail Pages
- Individual pages for each spirit (ember.html)

## Environment

- Port 8080: Nginx frontend
- Port 5001: Flask backend
- Database persisted in `data/` directory

## Common Issues

### Port already in use
If you get port binding errors, stop existing containers:
```bash
docker compose down
docker ps  # check for any remaining containers
```

### Database schema mismatch
Delete the database to recreate with correct schema:
```bash
rm data/spirits.db
docker compose restart backend
```

## Development Notes

- Frontend makes API calls to `/api/` which nginx proxies to backend
- Backend runs inside container on port 5000, exposed on host as 5001
- CORS is enabled on backend for cross-origin requests
- Healthcheck ensures backend is ready before frontend starts
