# System Architecture

## Overview

The system consists of a browser dashboard, an Nginx web server, a Flask API, and a Redis database. Docker Compose runs the services and connects them on an internal network.

```text
Browser ── HTTP :8080 ──► Nginx (web)
                            ├── /       ──► Dashboard HTML
                            └── /api/*  ──► Flask + Gunicorn (api) ──► Redis

Camera simulator ── POST /api/entry ──► Nginx ──► API ──► Redis
```

## Services

| Service | Responsibility | Exposure and configuration |
<<<<<<< HEAD
|---|---|---|
=======
| --- | --- | --- |
>>>>>>> 1527ce5 (Translate documentation and user interface to English; update CI workflow and Docker configuration for clarity.)
| `web` | Serves `index.html` and reverse-proxies `/api/` requests to the API through Nginx. | Maps host port `8080` to container port `80`. |
| `api` | Provides the Flask API, served by Gunicorn, and implements the parking-lot logic. | Available to services on the Docker network at port `5000`; no host port is published. |
| `redis` | Stores parked cars and statistics. | Available to the API on the Docker network; stores data in the `redis-data` volume. |

## Request flow

1. The browser loads the dashboard from `http://localhost:8080`.
2. The dashboard sends requests to `/api/` on the same origin. Nginx forwards them to the `api` service, so the browser does not connect directly to Redis or to a separate API origin.
3. The API reads and writes data in Redis and returns JSON responses.
4. The dashboard refreshes the car list and statistics every two seconds and allows users to register entries and release cars.
5. `simulate_camera.sh` simulates a camera by sending `POST /api/entry` through Nginx.

## API endpoints

| Operation | Endpoint | Purpose |
<<<<<<< HEAD
|---|---|---|
=======
| --- | --- | --- |
>>>>>>> 1527ce5 (Translate documentation and user interface to English; update CI workflow and Docker configuration for clarity.)
| Check API and Redis connectivity | `GET /api/health` | Returns a healthy status after a Redis `PING`. |
| Register an entry | `POST /api/entry` | Accepts JSON containing `plate`, validates the plate and lot capacity, and records the entry. |
| List cars and statistics | `GET /api/cars` | Returns parked cars, entry times, estimated fees, and parking statistics. |
| Release a car | `POST /api/exit/<plate>` | Removes the car and adds its fee to revenue. |

## Redis data model

- `parked` — a SET of license plates currently in the lot.
- `car:<plate>` — a HASH for each car, containing its entry time (`entered_at`).
- `stats` — a HASH containing total entries, rejected entries, and revenue.

Redis runs with AOF enabled (`--appendonly yes`), and its data is stored in `redis-data`, mounted at `/data` in the container. Therefore, `docker compose down` preserves the data; `docker compose down -v` also removes the volume.

## Design and operational decisions

- **Nginx as the single entry point:** The dashboard and API share one origin, and the API port is not published directly to the host.
- **Redis readiness check:** Redis runs a health check using `redis-cli ping`; the API starts only after Redis is healthy (`depends_on` with `condition: service_healthy`).
- **Polling instead of WebSockets:** The dashboard refreshes every two seconds, a simple approach suited to this project.
- **Time-based fees:** Fees are rounded up to whole minutes, with a one-minute minimum; the rate is configured through `RATE_PER_MINUTE`.
- **Compose settings:** `CAPACITY` sets the parking capacity; the service defaults are 10 spaces and 2 credits per minute.
- **API container:** Gunicorn serves Flask, and the container runs as a non-root user.
- **Browser input rendering:** License plates are displayed using `textContent` rather than interpreted as HTML.
