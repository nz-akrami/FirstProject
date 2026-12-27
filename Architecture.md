# System Architecture

The project follows a simple three-layer REST API architecture.

```mermaid
flowchart TD
    A[Client / Web or Mobile App] -->|HTTP JSON requests| B[REST API]
    B --> C[Users Controller]
    B --> D[Tasks Controller]
    C --> E[Service Layer]
    D --> E
    E --> F[(Database)]
    F --> E
    E --> C
    E --> D
    C -->|JSON response| A
    D -->|JSON response| A
```

## Layer responsibilities
1. **Client**: sends HTTP requests and displays responses.
2. **REST API / Controllers**: receives requests, checks routes and returns HTTP responses.
3. **Service layer**: contains the application rules for users and tasks.
4. **Database**: stores users and tasks.

## Resource relationship
- One user can have multiple tasks.
- Each task belongs to one user.
- The `userId` field connects a task to its owner.
