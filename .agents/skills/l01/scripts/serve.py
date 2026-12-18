"""Serve only the learner's page from the project working directory."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

PAGE = Path("my-notes.html")
HOST = "127.0.0.1"


class Preview(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.headers.get("Host") != f"{HOST}:{self.server.server_port}":
            return self.send_error(400)
        if self.path != "/" + PAGE.name or PAGE.is_symlink():
            return self.send_error(404)
        try:
            html = PAGE.read_bytes()
        except OSError:
            return self.send_error(404)
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(html)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        if self.command == "GET":
            self.wfile.write(html)

    do_HEAD = do_GET


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("port", type=int, nargs="?", default=8000)
    args = parser.parse_args()
    if not PAGE.is_file() or PAGE.is_symlink():
        parser.error("Run in the project folder containing my-notes.html")
    if not 1024 <= args.port <= 65535:
        parser.error("Expected a port between 1024 and 65535")
    with ThreadingHTTPServer((HOST, args.port), Preview) as server:
        print(f"http://{HOST}:{server.server_port}/{PAGE.name}", flush=True)
        server.serve_forever()
