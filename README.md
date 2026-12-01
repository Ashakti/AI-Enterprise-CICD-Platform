\# AI-Powered Enterprise CI/CD \& Container Deployment Platform



\## Project Overview



This project demonstrates an automated CI/CD pipeline for a Python Flask application using GitHub Actions and Docker.



The pipeline automatically runs application tests, builds a Docker image, and publishes the image to Docker Hub. It also includes a Python-based rule-driven failure analyzer that identifies common pipeline errors and suggests corrective actions.



The project demonstrates practical DevOps concepts such as Continuous Integration, automated testing, containerization, image publishing, and pipeline troubleshooting.



\## Project Objectives



\- Build an automated CI/CD pipeline using GitHub Actions.

\- Run automated unit tests whenever code is pushed.

\- Build Docker images automatically.

\- Publish Docker images to Docker Hub.

\- Implement automated failure analysis for common pipeline errors.

\- Deploy and verify the containerized application locally.



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.12 | Application and diagnostic scripting |

| Flask | Web application framework |

| Docker | Application containerization |

| Docker Hub | Container image registry |

| Git \& GitHub | Source code management |

| GitHub Actions | CI/CD automation |

| unittest | Automated application testing |

| YAML | Pipeline configuration |



\## System Architecture



```mermaid

flowchart TD

&#x20;   A\[Developer] --> B\[GitHub Repository]

&#x20;   B --> C\[GitHub Actions Workflow]



&#x20;   C --> D\[Checkout Source Code]

&#x20;   D --> E\[Setup Python Environment]

&#x20;   E --> F\[Install Dependencies]

&#x20;   F --> G\[Run Automated Tests]



&#x20;   G -->|Tests Passed| H\[Build Docker Image]

&#x20;   H --> I\[Login to Docker Hub]

&#x20;   I --> J\[Push Docker Image]

&#x20;   J --> K\[Docker Hub Registry]

&#x20;   K --> L\[Manual Docker Pull]

&#x20;   L --> M\[Run Container]

&#x20;   M --> N\[Flask Application]



&#x20;   G -->|Tests Failed| O\[Python Failure Analyzer]

&#x20;   H -->|Build or Push Failed| O

&#x20;   I -->|Login Failed| O

&#x20;   O --> P\[Identify Error and Suggest Fix]

```



\## CI/CD Pipeline Workflow



1\. Developer pushes code to the GitHub repository.

2\. GitHub Actions automatically triggers the workflow.

3\. The pipeline checks out the source code.

4\. Python 3.12 environment is configured.

5\. Required dependencies are installed.

6\. Automated unit tests are executed.

7\. If tests pass, Docker builds the application image.

8\. GitHub Actions authenticates with Docker Hub using GitHub Secrets.

9\. The Docker image is published with `latest` and commit-specific tags.

10\. If a pipeline failure occurs, the Python failure analyzer identifies common errors and suggests possible fixes.



\*\*Note:\*\* Container deployment from Docker Hub is currently performed manually using Docker commands. Automated deployment to a cloud environment is a future enhancement.



\## Application Endpoints



| Endpoint | Description |

|---|---|

| `/` | Returns application information and running status |

| `/health` | Returns application health status |



Example health response:



```json

{

&#x20; "status": "healthy"

}

```



\## Automated Testing



The project uses Python's built-in `unittest` framework.



Current test coverage includes:



\- Home endpoint returns HTTP 200.

\- Health endpoint returns HTTP 200.

\- Health endpoint returns the expected healthy status.



Run tests locally using Docker:



```cmd

docker run --rm -v "%cd%:/app" -w /app python:3.12-slim sh -c "pip install -q -r requirements.txt \&\& python -m unittest discover -s tests -v"

```



\## Docker Implementation



Build the Docker image:



```cmd

docker build -t ai-enterprise-cicd:v1 .

```



Run the application:



```cmd

docker run -d -p 5000:5000 --name enterprise-cicd-app ai-enterprise-cicd:v1

```



Access the application:



\- Application: http://localhost:5000/

\- Health check: http://localhost:5000/health



\## Docker Hub Integration



Docker Hub repository:



https://hub.docker.com/repository/docker/ashaktiagni15/ai-enterprise-cicd-platform/general



Pull the published image:



```cmd

docker pull ashaktiagni15/ai-enterprise-cicd-platform:latest

```



Run the pulled image:



```cmd

docker run -d -p 5001:5000 --name enterprise-cicd-deployed ashaktiagni15/ai-enterprise-cicd-platform:latest

```



Verify:



\- Application: http://localhost:5001/

\- Health check: http://localhost:5001/health



\## AI-Assisted Pipeline Failure Analysis



The project includes a Python diagnostic script:



`scripts/ai\_failure\_analyzer.py`



It uses rule-based error detection to identify common CI/CD problems, including:



\- Missing Python dependencies.

\- Docker build errors.

\- Docker Hub authentication failures.

\- Permission errors.

\- Connection failures.

\- Pipeline timeouts.

\- Automated test failures.



The analyzer prints the detected issue and a suggested corrective action.



It is integrated into the GitHub Actions workflow and runs when a pipeline failure is detected.



\*\*Implementation note:\*\* This version uses rule-based diagnostic logic, not a generative AI model. Generative AI-powered log analysis is a potential future enhancement.



\## GitHub Actions Secrets



The workflow uses the following GitHub repository secrets:



| Secret | Purpose |

|---|---|

| `DOCKERHUB\_USERNAME` | Docker Hub username |

| `DOCKERHUB\_TOKEN` | Docker Hub access token |



Sensitive credentials are stored in GitHub Secrets rather than hardcoded in the source code.



\## Project Validation



The following functionality has been tested:



\- Flask application runs successfully.

\- Home and health endpoints return successful responses.

\- Automated unit tests pass.

\- Docker image builds successfully.

\- Docker image is published to Docker Hub.

\- Published image can be pulled and run locally.

\- GitHub Actions pipeline completes successfully.

\- A controlled test failure triggers the failure analyzer.

\- Restoring the test produces a successful pipeline run.



\## Future Enhancements



\- Automated deployment to AWS.

\- Integration with Amazon ECS or another container orchestration platform.

\- Generative AI-powered pipeline log analysis.

\- Slack or email notifications for pipeline failures.

\- Deployment approval and rollback mechanisms.

\- Monitoring and observability integration.



\## Repository Structure



```text

AI-Enterprise-CICD-Platform/

│

├── .github/

│   └── workflows/

│       └── cicd-pipeline.yml

│

├── docs/

│

├── scripts/

│   └── ai\_failure\_analyzer.py

│

├── tests/

│   └── test\_app.py

│

├── app.py

├── Dockerfile

├── requirements.txt

├── .gitignore

└── README.md

```



\## Author



\*\*Ashakti Agnihotri\*\*



GitHub: https://github.com/Ashakti



Project Repository: https://github.com/Ashakti/AI-Enterprise-CICD-Platform

