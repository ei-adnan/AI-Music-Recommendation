from http.server import HTTPServer, BaseHTTPRequestHandler

class TestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Server is working!")

server = HTTPServer(("localhost", 8888), TestHandler)
print("Server running on http://localhost:8888")
server.handle_request()