# Storage Design

## 1. Main data and cache

| Data | Storage | Reason |
|---|---|---|
| Task ID | SQLite | Must remain stable and persistent |
| Task title | SQLite | Main task information |
| Task completion status | SQLite | Must be saved between runs |
| Recently read task objects | In-memory dictionary cache | Speeds up repeated reads temporarily |

## 2. How the cache works
1. The program first checks the cache when one task is requested.
2. If the task is not cached, it reads the task from SQLite.
3. The result is put in the cache for the next request.
4. When a task changes or is deleted, its cached copy is removed.
5. The cache can be cleared at any time; SQLite still contains the main data.

The cache is not the source of truth. If the program stops, the cache disappears, but the SQLite data remains.

## 3. Why SQLite instead of Redis or MongoDB?
- **SQLite (selected):** best fit for a small project with structured records and a durable local database.
- **Redis:** very fast and useful as a shared cache, but it adds another service and is not needed for this beginner project.
- **MongoDB:** suitable for flexible document-shaped data; this Task Manager has simple, consistent fields, so a relational table is easier.

## 4. Future improvement
If many users access the application at the same time from different servers, Redis can be introduced as a shared cache while SQLite is replaced by a server database when needed.
