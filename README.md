# Student Task Manager API

A simple REST API design for managing users and their tasks.

## Project resources
- **Users**: stores and manages user information.
- **Tasks**: stores tasks associated with users.

## API documentation
- [Users endpoints](Users.md)
- [Tasks endpoints](Tasks.md)
- [Architecture diagram](Architecture.md)

## Base URL
`/api/v1`

## General conventions
- Request and response bodies use JSON.
- Resource names are plural.
- A task belongs to one user.
- IDs are unique identifiers.

## Example relationships
One user can have many tasks. Each task is associated with one user through `userId`.
