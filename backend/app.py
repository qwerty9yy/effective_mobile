from http.server import HTTPServer, BaseHTTPRequestHandler
import logging

host = '0.0.0.0'
port = 8080

class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/plain; charset=utf-8')
            self.end_headers()
            self.wfile.write("Hello from Effective Mobile!".encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer((host, port), MyHandler)
logging.info(f"Server started at http://{host}:{port}")
server.serve_forever()