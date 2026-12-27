import json
import unittest
from http.client import HTTPConnection
from threading import Thread
from app import create_server


class SecurityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server()
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def request(self, method, path, role=None, body=None):
        connection = HTTPConnection("127.0.0.1", 8000)
        headers = {}
        if role:
            headers["X-Role"] = role
        payload = None
        if body is not None:
            payload = json.dumps(body)
            headers["Content-Type"] = "application/json"
        connection.request(method, path, body=payload, headers=headers)
        result = connection.getresponse()
        data = result.read()
        status = result.status
        connection.close()
        return status, data

    def test_missing_role_is_rejected(self):
        status, _ = self.request("GET", "/tasks")
        self.assertEqual(status, 401)

    def test_member_can_view_tasks(self):
        status, _ = self.request("GET", "/tasks", "Member")
        self.assertEqual(status, 200)

    def test_member_cannot_view_users(self):
        status, _ = self.request("GET", "/users", "Member")
        self.assertEqual(status, 403)

    def test_admin_can_view_users(self):
        status, _ = self.request("GET", "/users", "Admin")
        self.assertEqual(status, 200)

    def test_member_cannot_delete_tasks(self):
        status, _ = self.request("DELETE", "/tasks", "Member")
        self.assertEqual(status, 403)


if __name__ == "__main__":
    unittest.main()
