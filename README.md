# Chapter 7 - Storage for Student Task Manager

This project demonstrates a simple storage design for a Python Task Manager.

## Recommended design
- **Primary data:** SQLite database (`tasks.db`). Tasks must remain available after the program closes, so they are stored persistently.
- **Cache:** an in-memory Python dictionary. It temporarily keeps recently requested task data to make repeated reads faster. The cache can be cleared or rebuilt from SQLite.
- **Why SQLite?** This is a small learning project with structured task records and relationships. SQLite is lightweight, needs no separate database server, and supports SQL queries and transactions.
- **Why not Redis as the main database?** Redis is excellent for fast caching, but for this small project SQLite is simpler as the durable primary store. Redis could be added later as a shared cache if the application grows.
- **Why not MongoDB?** MongoDB is useful when records have flexible or changing document structures. The Task Manager has predictable fields (`id`, `title`, `done`), so a relational SQLite table is a straightforward fit.

## Run
```bash
python app.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

The database file is created automatically when the app is used.
