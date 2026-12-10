from urllib.parse import urlparse, parse_qs
from _lib import ytm, norm, send, BaseHandler

class handler(BaseHandler):
    def do_GET(self):
        q = (parse_qs(urlparse(self.path).query).get("q") or [""])[0].strip()
        if not q:
            return send(self, {"items": []})
        try:
            items = [x for x in map(norm, ytm.search(q, filter="songs", limit=25)) if x]
            send(self, {"items": items})
        except Exception as e:
            send(self, {"error": str(e)}, 500)
