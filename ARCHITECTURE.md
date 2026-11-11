# החלטות ארכיטקטוניות

1. **Nginx כ-reverse proxy**: הדפדפן מדבר עם מקור אחד בלבד, ולכן אין CORS ושרת ה-API לא חשוף החוצה.
2. **Redis עם `--appendonly yes` + named volume**: כל כתיבה נרשמת ל-`/data`, והוולום שורד `docker compose down`. רק `down -v` מוחק אותו.
3. **`depends_on` + healthcheck**: ה-API עולה רק אחרי ש-Redis מגיב ל-`PING`.
4. **מבני נתונים**: SET של לוחיות בחניון (בדיקת חברות ב-O(1)), HASH לכל רכב, HASH לסטטיסטיקות.
5. **Polling כל 2 שניות** במקום WebSocket: פשוט יותר, ומספיק לצורך הפרויקט.
6. **Gunicorn ומשתמש לא-root** ב-Dockerfile של ה-API: פרקטיקת אבטחה בסיסית.
7. **Matrix ב-CI**: אותו Job רץ על `api` ועל `web`.
8. **`textContent` בלבד ב-JS**: הלוחית מגיעה מקלט חיצוני, ולכן מונעים XSS.
