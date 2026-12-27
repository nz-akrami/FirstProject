import json
import threading
import unittest
from urllib.request import urlopen
from urllib.error import HTTPError

from app import create_server


class BackendTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server(port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_home_returns_200(self):
        with urlopen(self.base_url + "/") as response:
            self.assertEqual(response.status, 200)

    def test_home_returns_expected_message(self):
        with urlopen(self.base_url + "/") as response:
            data = json.loads(response.read().decode("utf-8"))
            self.assertEqual(data["message"], "Backend is running")

    def test_home_returns_chapter_number(self):
        with urlopen(self.base_url + "/") as response:
            data = json.loads(response.read().decode("utf-8"))
            self.assertEqual(data["chapter"], 5)

    def test_home_returns_json_content_type(self):
        with urlopen(self.base_url + "/") as response:
            self.assertIn("application/json", response.headers.get("Content-Type", ""))

    def test_unknown_path_returns_404(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(self.base_url + "/unknown")
        self.assertEqual(error.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
