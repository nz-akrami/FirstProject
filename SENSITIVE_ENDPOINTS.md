# Sensitive Endpoints

| Endpoint | Method | Required access | Why it is sensitive |
|---|---|---|---|
| `/users` | GET | Admin | Exposes user information. |
| `/tasks` | DELETE | Manager or Admin | Removes task data. |
| `/tasks` | POST | Any signed-in role | Changes stored project data. |
| `/tasks` | GET | Any signed-in role | Shows task information. |

The server checks permissions before returning protected information or changing data.
