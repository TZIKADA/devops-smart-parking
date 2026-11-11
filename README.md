# 🛸 Smart Parking — Starship Parking Lot

![CI](../../actions/workflows/ci.yml/badge.svg)

A Track 2 full-stack smart parking system. An IoT camera sends a detected license plate to the API, and a guard dashboard updates in near real time.

## Architecture

```text
Browser ──► web (Nginx :8080) ──/api/──► api (Flask) ──► redis (+ redis-data volume)
Camera ──POST /api/entry───────────────►
```

| Service | Role |
| --- | --- |
| `web` | Serves the dashboard HTML and reverse-proxies `/api/` requests to the API. |
| `api` | Flask + Gunicorn API: `POST /api/entry`, `GET /api/cars`, `POST /api/exit/<plate>`. |
| `redis` | Stores parking data using AOF persistence and a named volume. |

## Run

```bash
docker compose up -d --build
# Dashboard: http://localhost:8080
./simulate_camera.sh NCC-1701     # Simulate a camera
```

## Demonstrate persistence

```bash
docker compose down        # Do not add -v!
docker compose up -d
# The parked cars should still appear on the dashboard.
```

## Personal features

- Starship parking theme 🛸 with dark/light mode
- Per-minute parking fee (`RATE_PER_MINUTE`)
- Full-capacity alert and rejection of additional entries
- Release button that calculates the fee and adds it to revenue
- Easter eggs: try the plates `NCC-1701`, `OUTATIME`, and `MILLENNIUM`

## CI/CD

`.github/workflows/ci.yml` builds both images on pushes, validates the Compose configuration, and publishes images to GHCR on pushes to `main` and version tags. Published tags include the commit SHA, `latest` on the default branch, and the version for version-tag pushes.

## Team and contributions

This project is currently being completed by one person. Fill in your name and actual contributions. If teammates join, add a row for each and keep only real contributors.

| Name | Role / contribution |
| --- | --- |
| `[Your name]` | `[Describe your actual work, such as API, Docker, UI, or documentation]` |
| `[Additional teammate, if any]` | `[Actual contribution]` |
| `[Additional teammate, if any]` | `[Actual contribution]` |
