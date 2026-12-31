[![Flask CI Pipeline](https://github.com/sowmithra2007/docker-internship/actions/workflows/ci.yml/badge.svg)](https://github.com/sowmithra2007/docker-internship/actions/workflows/ci.yml)# Containerise an App with Docker

## Project Description
A Python Flask web application containerised
using Docker with PostgreSQL database.

## Technologies Used
- Python
- Flask
- Docker
- Docker Compose
- PostgreSQL

## Application Endpoints
- / : Home page
- /health : Database health check

## Run the Application

docker compose up --build -d

## Stop the Application

docker compose down
## Screenshots
## CI/CD Pipeline – GitHub Actions

### Workflow Status
The GitHub Actions badge shows whether the pipeline passes or fails.

### Pipeline Steps

1. Checkout code – Downloads the repository code.
2. Set up Python – Installs Python 3.11.
3. Install dependencies – Installs Flask and required packages.
4. Run automated tests – Executes three Python tests.
5. Build Docker image – Builds the application Docker image.

### Failed Workflow
A test was intentionally changed to produce a failure.
![Failed Run](failed-run.png)

### Passing Workflow
The test was corrected and the workflow passed successfully.
![Passing Run](passing-run.png)
### Running Flask Application
![Running App](running-app.png)

### Docker Containers
![Docker PS Output](docker-ps.png)
