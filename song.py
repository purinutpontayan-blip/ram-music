from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from _lib import preflight, ytm, thumb, send

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        preflight(self)

    def do_GET(self):
        vid = (parse_qs(urlparse(self.path).query).get("videoId") or [""])[0]
        try:
            d = ytm.get_song(vid)["videoDetails"]
            send(self, {"videoId": vid, "title": d["title"], "artist": d.get("author", ""),
                        "duration": int(d.get("lengthSeconds", 0)), "thumb": thumb(d["thumbnail"]["thumbnails"])}, cache=86400)
        except Exception as e:
            send(self, {"error": str(e)}, 500)
