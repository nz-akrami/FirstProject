# Chapter 4 - Dockerizing a Simple Backend

This project is a small Python backend that returns JSON responses.

## Project files

- `app.py`: starts the backend server.
- `Dockerfile`: describes how to build the Docker image.
- `.dockerignore`: excludes unnecessary files from the image.

## Build the Docker image

```bash
docker build -t simple-backend .
```

## Run the container with port mapping

```bash
docker run -d -p 8080:8000 --name simple-backend-container simple-backend
```

Port mapping means that port `8080` on the computer is connected to port `8000` inside the container.

## Test the backend

Open this address in a browser:

`http://localhost:8080`

Expected response:

```json
{
  "message": "Backend is running",
  "chapter": 4
}
```

## Stop the container

```bash
docker stop simple-backend-container
```

## Remove the container

```bash
docker rm simple-backend-container
```
