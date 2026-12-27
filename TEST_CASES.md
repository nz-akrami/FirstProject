# Five Test Cases

| No. | Test case | Input / action | Expected result |
|---|---|---|---|
| 1 | Check home endpoint status | Send `GET /` | `200 OK` |
| 2 | Check response message | Send `GET /` | Message is `Backend is running` |
| 3 | Check chapter value | Send `GET /` | Chapter value is `5` |
| 4 | Check response format | Send `GET /` | Content-Type contains `application/json` |
| 5 | Check unknown endpoint | Send `GET /unknown` | `404 Not Found` |

These tests are implemented in `tests/test_app.py`.
