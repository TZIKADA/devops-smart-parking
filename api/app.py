import math
import os
import re
import time

import redis
from flask import Flask, jsonify, request

app = Flask(__name__)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, decode_responses=True)

CAPACITY = int(os.getenv("CAPACITY", "10"))
RATE = float(os.getenv("RATE_PER_MINUTE", "2"))
PLATE_RE = re.compile(r"^[A-Z0-9\-]{3,10}$")

# Redis keys:
#   parked          -> SET של לוחיות שכרגע בחניון
#   car:<plate>     -> HASH {entered_at}
#   stats           -> HASH {total_entries, rejected, revenue}

EASTER_EGGS = {
    "NCC-1701": "הקפטן על הסיפון! הוקצה מקום ליד הגשר 🖖",
    "OUTATIME": "88 מייל לשעה? כאן החניון, לא מנהרת זמן ⚡",
    "MILLENNIUM": "עשינו את ריצת קסל ב-12 פרסקים. חנה כאן 😎",
}


def fee(entered_at, now=None):
    now = now or time.time()
    minutes = max(1, math.ceil((now - entered_at) / 60))
    return round(minutes * RATE, 2)


def stats():
    s = r.hgetall("stats")
    inside = r.scard("parked")
    return {
        "total_entries": int(s.get("total_entries", 0)),
        "rejected": int(s.get("rejected", 0)),
        "revenue": float(s.get("revenue", 0)),
        "inside": inside,
        "capacity": CAPACITY,
        "full": inside >= CAPACITY,
    }


@app.get("/api/health")
def health():
    r.ping()
    return {"status": "ok"}


@app.post("/api/entry")
def entry():
    """נקודת הקצה שאליה המצלמה שולחת לוחית שפוענחה."""
    data = request.get_json(silent=True) or {}
    plate = str(data.get("plate", "")).strip().upper()
    if not PLATE_RE.match(plate):
        return jsonify(error="לוחית לא תקינה"), 400
    if r.sismember("parked", plate):
        return jsonify(error="הרכב כבר בחניון"), 409
    if r.scard("parked") >= CAPACITY:
        r.hincrby("stats", "rejected", 1)
        return jsonify(error="החניון מלא! 🚫"), 503

    now = time.time()
    pipe = r.pipeline()
    pipe.hset(f"car:{plate}", mapping={"entered_at": now})
    pipe.sadd("parked", plate)
    pipe.hincrby("stats", "total_entries", 1)
    pipe.execute()
    return jsonify(plate=plate, entered_at=now,
                   message=EASTER_EGGS.get(plate, "ברוכים הבאים לחניון הכוכבים 🚀")), 201


@app.get("/api/cars")
def cars():
    """נקודת הקצה שממנה לוח הבקרה שואב נתונים."""
    now = time.time()
    result = []
    for plate in r.smembers("parked"):
        entered = float(r.hget(f"car:{plate}", "entered_at") or now)
        result.append({"plate": plate, "entered_at": entered, "fee": fee(entered, now)})
    result.sort(key=lambda c: c["entered_at"], reverse=True)
    return jsonify(cars=result, stats=stats())


@app.post("/api/exit/<plate>")
def release(plate):
    """שחרור רכב: מחשב תשלום, מסיר מהחניון ומוסיף להכנסות."""
    plate = plate.upper()
    if not r.sismember("parked", plate):
        return jsonify(error="הרכב לא נמצא"), 404
    entered = float(r.hget(f"car:{plate}", "entered_at"))
    total = fee(entered)
    pipe = r.pipeline()
    pipe.srem("parked", plate)
    pipe.delete(f"car:{plate}")
    pipe.hincrbyfloat("stats", "revenue", total)
    pipe.execute()
    return jsonify(plate=plate, fee=total)
