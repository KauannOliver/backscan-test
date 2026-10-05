"""Retired endpoint: browser coordinates are never processed or forwarded."""
from http.server import BaseHTTPRequestHandler
import json

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        self.send_response(410)
        self.send_header("Content-Type", "application/json")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(json.dumps({"error": "Location forwarding has been retired. Use the local-only browser demo."}).encode())

    def log_message(self, format, *args):
        pass
