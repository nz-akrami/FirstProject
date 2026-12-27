# Users Resource

Base path: `/api/v1/users`

| Method | Endpoint | Purpose | Success status |
|---|---|---|---|
| GET | `/api/v1/users` | Get all users | `200 OK` |
| GET | `/api/v1/users/{id}` | Get one user by ID | `200 OK` |
| POST | `/api/v1/users` | Create a user | `201 Created` |
| PUT | `/api/v1/users/{id}` | Replace a user's information | `200 OK` |
| PATCH | `/api/v1/users/{id}` | Update selected user fields | `200 OK` |
| DELETE | `/api/v1/users/{id}` | Delete a user | `204 No Content` |

## Example user JSON
```json
{
  "id": 1,
  "name": "Sara Ahmadi",
  "email": "sara@example.com"
}
```

## Common error status codes
- `400 Bad Request`: invalid input.
- `404 Not Found`: user does not exist.
- `409 Conflict`: email is already in use.
- `500 Internal Server Error`: unexpected server error.
