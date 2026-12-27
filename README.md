# Chapter 5 - Testing and CI/CD

This project continues the simple Python backend from Chapter 4.

## Project contents

- `app.py`: simple HTTP backend.
- `tests/test_app.py`: five automated test cases.
- `TEST_CASES.md`: test case table.
- `PIPELINE.md`: CI pipeline diagram, failure stage, and Docker explanation.
- `Dockerfile`: builds the backend Docker image.
- `.dockerignore`: excludes unnecessary files from the Docker build.
- `.github/workflows/ci.yml`: GitHub Actions workflow.

## Run tests locally

```bash
python -m unittest discover -s tests -v
```

## Build the Docker image

```bash
docker build -t simple-backend .
```

## Run the container

```bash
docker run -d -p 8080:8000 --name simple-backend-container simple-backend
```

Open `http://localhost:8080` in a browser to test the backend.

## Pipeline behavior

When code is pushed to GitHub or a pull request is opened, GitHub Actions runs the tests. If they pass, it builds the Docker image. If a test fails, the workflow stops before the image build.
