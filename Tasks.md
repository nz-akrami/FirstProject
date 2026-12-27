# Tasks Resource

Base path: `/api/v1/tasks`

| Method | Endpoint | Purpose | Success status |
|---|---|---|---|
| GET | `/api/v1/tasks` | Get all tasks | `200 OK` |
| GET | `/api/v1/tasks/{id}` | Get one task by ID | `200 OK` |
| POST | `/api/v1/tasks` | Create a task | `201 Created` |
| PUT | `/api/v1/tasks/{id}` | Replace a task | `200 OK` |
| PATCH | `/api/v1/tasks/{id}` | Update selected task fields | `200 OK` |
| DELETE | `/api/v1/tasks/{id}` | Delete a task | `204 No Content` |
| GET | `/api/v1/users/{userId}/tasks` | Get tasks belonging to a user | `200 OK` |

## Example task JSON
```json
{
  "id": 101,
  "title": "Finish chapter 2 activity",
  "description": "Document the API resources and endpoints",
  "completed": false,
  "userId": 1
}
```

## Common error status codes
- `400 Bad Request`: invalid input.
- `404 Not Found`: task or related user does not exist.
- `500 Internal Server Error`: unexpected server error.
