# CI/CD Pipeline

The project uses GitHub Actions as a simple CI pipeline.

## Pipeline diagram

```mermaid
flowchart TD
    A[Developer pushes code] --> B[GitHub Actions starts]
    B --> C[Checkout source code]
    C --> D[Set up Python]
    D --> E[Run 5 automated tests]
    E --> F{Do all tests pass?}
    F -->|Yes| G[Build Docker image]
    G --> H[Pipeline succeeds]
    F -->|No| I[Pipeline fails]
    I --> J[Review and fix the code]
    J --> A
```

## Test failure stage

The pipeline can fail at **Run 5 automated tests**. If any test fails, the workflow stops and the Docker image build step does not run. The developer checks the error, fixes the code, and pushes the change again.

## Connection between the pipeline and Docker

1. GitHub Actions downloads the project source code.
2. It installs the required Python version.
3. It runs the automated tests.
4. If all tests pass, it builds a Docker image using the `Dockerfile`.
5. The image can then be used to run the backend in a container.

In this activity, the pipeline builds the image but does not publish it to a registry or deploy it to a server.
