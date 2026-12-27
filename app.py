from http.server import BaseHTTPRequestHandler, HTTPServer
import json

TASKS = [
    {"id": 1, "title": "Finish the assignment", "done": False}
]
USERS = [
    {"id": 1, "name": "Student One", "role": "Member"},
    {"id": 2, "name": "Project Manager", "role": "Manager"}
]

ROLES = {"Member", "Manager", "Admin"}


def response(handler, status, data):
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.end_headers()
    handler.wfile.write(json.dumps(data, ensure_ascii=False).encode("utf-8"))


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        role = self.headers.get("X-Role")

        if role not in ROLES:
            return response(self, 401, {"error": "Authentication required"})

        if self.path == "/tasks":
            return response(self, 200, {"tasks": TASKS})

        if self.path == "/users":
            if role != "Admin":
                return response(self, 403, {"error": "Admin access required"})
            return response(self, 200, {"users": USERS})

        return response(self, 404, {"error": "Not found"})

    def do_POST(self):
        role = self.headers.get("X-Role")
        if role not in ROLES:
            return response(self, 401, {"error": "Authentication required"})

        if self.path != "/tasks":
            return response(self, 404, {"error": "Not found"})

        length = int(self.headers.get("Content-Length", "0"))
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            return response(self, 400, {"error": "Invalid JSON"})

        title = data.get("title")
        if not isinstance(title, str) or not title.strip():
            return response(self, 400, {"error": "A task title is required"})

        task = {"id": len(TASKS) + 1, "title": title.strip(), "done": False}
        TASKS.append(task)
        return response(self, 201, {"task": task})

    def do_DELETE(self):
        role = self.headers.get("X-Role")
        if role not in ROLES:
            return response(self, 401, {"error": "Authentication required"})

        if self.path != "/tasks":
            return response(self, 404, {"error": "Not found"})

        if role not in {"Manager", "Admin"}:
            return response(self, 403, {"error": "Manager or Admin access required"})

        TASKS.clear()
        return response(self, 200, {"message": "All tasks deleted"})


def create_server():
    return HTTPServer(("127.0.0.1", 8000), RequestHandler)


if __name__ == "__main__":
    server = create_server()
    print("Server is running on http://127.0.0.1:8000")
    server.serve_forever()
