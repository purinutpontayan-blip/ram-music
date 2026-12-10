from http.server import BaseHTTPRequestHandler
from _lib import preflight, ytm, norm, send

FALLBACK = [("เพลงไทยฮิต", "เพลงไทย ฮิต"), ("เพลงสากลมาแรง", "top hits 2026"), ("ลูกทุ่งยอดนิยม", "ลูกทุ่ง ฮิต"), ("K-POP", "kpop hits")]

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        preflight(self)

    def do_GET(self):
        sections = []
        try:
            for s in ytm.get_home(limit=6):
                items = [x for x in map(norm, s.get("contents") or []) if x]
                if len(items) >= 3:
                    sections.append({"title": s.get("title", ""), "items": items})
        except Exception:
            pass
        if not sections:  # get_home ใช้ไม่ได้ -> ค้นหาแทน
            for title, q in FALLBACK:
                try:
                    items = [x for x in map(norm, ytm.search(q, filter="songs", limit=12)) if x]
                    if items:
                        sections.append({"title": title, "items": items})
                except Exception:
                    pass
        send(self, {"sections": sections}, cache=900)
