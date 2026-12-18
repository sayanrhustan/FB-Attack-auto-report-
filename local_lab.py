"""Loopback-only HTTP test service. It never listens on a public interface."""
import json
import threading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs

_EVENTS = []
_LOCK = threading.Lock()

class Handler(BaseHTTPRequestHandler):
    server_version = 'SayanLocalLab/1.0'

    def do_GET(self):
        parsed = urlsplit(self.path)
        if parsed.path != '/lab/ping':
            self.send_error(404)
            return
        if self.client_address[0] not in ('127.0.0.1', '::1'):
            self.send_error(403)
            return
        rid = parse_qs(parsed.query).get('rid', ['missing'])[0]
        event = {
            'time': datetime.now().strftime('%H:%M:%S.%f')[:-3],
            'request_id': rid, 'method': 'GET', 'path': parsed.path,
            'status': 200, 'source': self.client_address[0]
        }
        with _LOCK:
            _EVENTS.append(event)
            del _EVENTS[:-200]
        body = json.dumps(event).encode()
        self.send_response(200)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *_args):
        return

def start_server():
    server = ThreadingHTTPServer(('127.0.0.1',8765), Handler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread

def stop_server(server):
    server.shutdown()
    server.server_close()

def events():
    with _LOCK:
        return list(_EVENTS)

def clear_events():
    with _LOCK:
        _EVENTS.clear()
