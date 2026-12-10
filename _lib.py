import json, os
from http.server import BaseHTTPRequestHandler
from ytmusicapi import YTMusic

ytm = YTMusic()  # ไม่ต้องล็อกอิน

def thumb(t):
    t = t or []
    return t[-1]["url"] if t else ""

def norm(r):
    vid = r.get("videoId")
    if not vid:
        return None
    return {
        "videoId": vid,
        "title": r.get("title", ""),
        "artist": ", ".join(a["name"] for a in (r.get("artists") or []) if a.get("name")),
        "album": (r.get("album") or {}).get("name", "") if isinstance(r.get("album"), dict) else "",
        "duration": r.get("duration_seconds") or 0,
        "thumb": thumb(r.get("thumbnails")),
    }

# หน้าบ้านอยู่ Firebase Hosting (คนละโดเมน) -> ต้องเปิด CORS
# ตั้ง ALLOWED_ORIGIN ใน Vercel เช่น https://your-app.web.app (ค่าเริ่มต้น * ใช้ได้เพราะเป็นข้อมูลสาธารณะ)
ALLOWED_ORIGIN = os.environ.get("ALLOWED_ORIGIN", "*")

def cors(h):
    h.send_header("Access-Control-Allow-Origin", ALLOWED_ORIGIN)
    h.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
    h.send_header("Access-Control-Allow-Headers", "Content-Type")
    h.send_header("Access-Control-Max-Age", "86400")
    if ALLOWED_ORIGIN != "*":
        h.send_header("Vary", "Origin")

class BaseHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):  # preflight
        self.send_response(204)
        cors(self)
        self.end_headers()

def send(h, data, code=200, cache=300):
    body = json.dumps(data, ensure_ascii=False).encode()
    h.send_response(code)
    h.send_header("Content-Type", "application/json; charset=utf-8")
    h.send_header("Cache-Control", f"s-maxage={cache}, stale-while-revalidate=600" if code == 200 else "no-store")
    cors(h)
    h.end_headers()
    h.wfile.write(body)
