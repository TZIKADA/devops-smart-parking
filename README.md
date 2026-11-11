# 🛸 Smart Parking – חניון הכוכבים

![CI](../../actions/workflows/ci.yml/badge.svg)

מערכת חניון חכם (Track 2 – Full Stack). מצלמת IoT שולחת לוחית רישוי ל-API, ולוח בקרה לשומר מתעדכן בזמן אמת.

## ארכיטקטורה
```
דפדפן ──► web (Nginx :8080) ──/api/──► api (Flask) ──► redis (+ volume redis-data)
מצלמה ──POST /api/entry──────────────►
```
| שירות | תפקיד |
|---|---|
| `web` | מגיש את ה-HTML ומעביר `/api/` ל-API (reverse proxy) |
| `api` | Flask + Gunicorn: `POST /api/entry`, `GET /api/cars`, `POST /api/exit/<plate>` |
| `redis` | אחסון עם AOF + named volume |

## הרצה
```bash
docker compose up -d --build
# לוח בקרה: http://localhost:8080
./simulate_camera.sh NCC-1701     # מדמה מצלמה
```

## הוכחת Persistence (לדמו)
```bash
docker compose down        # בלי -v!
docker compose up -d
# הרכבים עדיין בלוח הבקרה
```

## הרכיב האישי שלנו
- נושא: חניון חלליות 🛸 + Dark/Light mode
- חישוב מחיר לפי דקות (`RATE_PER_MINUTE`)
- התראת חניון מלא + בלימת כניסות
- כפתור "שחרר" שמחשב תשלום ומצטבר להכנסות
- Easter Egg: נסו את הלוחיות `NCC-1701`, `OUTATIME`, `MILLENNIUM`

## CI/CD
`.github/workflows/ci.yml`: בנייה של שני ה-images בכל push, בדיקת `compose config`, ופרסום ל-GHCR (תגיות `sha`, `latest`, וגרסה ב-tag מסוג `v1.0.0`) מ-main.

## צוות
| שם | תרומה |
|---|---|
| ... | ... |
