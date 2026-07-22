# CollabDocs — Real-Time Collaborative Document Editor

A Google Docs-inspired collaborative editor where multiple users can edit the same document simultaneously with changes syncing instantly across all connected clients.

## Tech Stack
- **Django 4.2** — Backend framework
- **Django Channels** — WebSocket handling (ASGI)
- **Daphne** — ASGI server
- **Redis** — Channel layer for message broadcasting
- **PostgreSQL/SQLite** — Document persistence
- **Quill.js** — Rich text editor
- **Vanilla JavaScript** — WebSocket client

## Architecture

Browser (User A) ←──WebSocket──→ Daphne/Django Channels
│
Redis Channel Layer
│
Browser (User B) ←──WebSocket──→ Django Channels Consumer
│
SQLite DB


## Features
- Real-time document sync across multiple users
- User presence indicators (see who's editing)
- Auto-save to database on every change
- User authentication (register/login/logout)
- Shared document list

## Setup

```bash
git clone <your-repo-url>
cd collab-docs
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

**Requirements:** Redis must be running on `localhost:6379`

## Known Limitations
- No per-document access control — any authenticated user can edit any document. Production fix would add ownership checks in the WebSocket consumer before accepting the connection.
- No Operational Transformation — concurrent edits use Last Write Wins. Production fix would implement OT or CRDT for conflict resolution.
- Redis 5 compatibility — pinned to `redis==4.6.0` due to Redis 5 not supporting the `HELLO` command used by newer client versions.

