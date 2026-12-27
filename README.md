# Chapter 6 - Security

This project continues the simple Python Student Task Manager backend.

## Access levels
- Member: can view tasks and create a task.
- Manager: can view, create, update, and delete tasks.
- Admin: can do everything a Manager can do, and can view the user list.

## Sensitive endpoints
- `GET /users`: user information; Admin only.
- `DELETE /tasks`: deleting tasks; Manager or Admin.
- `POST /tasks`: creating tasks; Member, Manager, or Admin.
- `GET /tasks`: viewing tasks; all signed-in roles.

## Run
```bash
python app.py
```
The server starts on `http://127.0.0.1:8000`.

For this classroom demo, send a role in the `X-Role` request header (`Member`, `Manager`, or `Admin`). This header is only a simulation for learning access control. A real application must identify users through secure authentication and must never trust a role supplied directly by the client.

## Example
```bash
curl -H "X-Role: Member" http://127.0.0.1:8000/tasks
curl -H "X-Role: Admin" http://127.0.0.1:8000/users
```

## Tests
```bash
python -m unittest discover -s tests -v
```
