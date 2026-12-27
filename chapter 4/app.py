from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            response = {
                "message": "Backend is running",
                "chapter": 4
            }
            self.send_response(200)
        else:
            response = {"error": "Not found"}
            self.send_response(404)

        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps(response).encode("utf-8"))

server = HTTPServer(("0.0.0.0", 8000), RequestHandler)
print("Server is running on port 8000")
server.serve_forever()
