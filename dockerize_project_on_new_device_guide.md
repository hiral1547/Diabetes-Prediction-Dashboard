# Dockerizing a Project on a New Device / New Environment

This document explains the workflow commonly used by IT/software teams to run a Dockerized application on a new developer machine, test server, staging environment, or production environment.

The main idea is:

```text
Source Code / Git Repository
          |
          v
     Dockerfile
          |
          v
      Docker Image
          |
          v
   Container Registry
          |
          v
 New Device / Server
          |
          v
   Pull Docker Image
          |
          v
   Run Container
          |
          v
      Application
```

---

## 1. What needs to exist in the project?

A typical project repository contains:

```text
my-project/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── compose.yaml              # optional
├── .env.example              # optional
└── README.md
```

For an ML/Streamlit project:

```text
Diabetes_Prediction_Dashboard/
│
├── app.py
├── model.pkl
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

---

# 2. What is installed on the new device?

Usually the new machine does NOT need your entire development environment.

It generally needs:

1. Git (if source code will be cloned)
2. Docker Desktop on Windows/macOS, or Docker Engine on Linux
3. Access to the company's container registry
4. Access to required secrets/configuration
5. Optional: an IDE such as VS Code

The important point is:

> The application dependencies are installed inside the Docker image, not manually on every machine.

For example, the new machine does not necessarily need:

```text
Python
pandas
numpy
scikit-learn
Streamlit
```

installed globally if the application is already packaged in a Docker image.

---

# 3. Industry workflow: New developer machine

## Step 1 — Install Docker

Install Docker Desktop on Windows/macOS, or Docker Engine on Linux.

Verify:

```bash
docker --version
```

Then:

```bash
docker info
```

The Docker daemon/engine must be running.

---

# 4. Get the project source code

If the company uses Git:

```bash
git clone <company-repository>
```

Example:

```bash
git clone https://github.com/company/diabetes-dashboard.git
```

Then:

```bash
cd diabetes-dashboard
```

Check the project:

```bash
git status
```

---

# 5. Option A — Build the image locally

If the repository contains a Dockerfile, build the image:

```bash
docker build -t diabetes-dashboard:local .
```

The process is:

```text
Dockerfile
    |
    +-- Base image
    |
    +-- Install dependencies
    |
    +-- Copy application
    |
    +-- Configure startup command
    |
    v
Docker Image
```

Check the image:

```bash
docker images
```

You should see something similar to:

```text
REPOSITORY             TAG       IMAGE ID
diabetes-dashboard     local     abc123...
```

---

# 6. Run the application

For a Streamlit application:

```bash
docker run -p 8501:8501 diabetes-dashboard:local
```

Then open:

```text
http://localhost:8501
```

The port mapping means:

```text
Your computer:8501
        |
        v
Container:8501
        |
        v
Streamlit
```

---

# 7. Option B — Pull a pre-built company image

In many IT companies, developers do NOT build the image themselves.

A CI/CD pipeline builds the image and pushes it to a container registry.

Typical workflow:

```text
Developer
   |
   | git push
   v
GitHub / GitLab
   |
   v
CI/CD
   |
   | docker build
   v
Docker Image
   |
   | docker push
   v
Container Registry
```

The new machine then pulls the already-built image.

Example:

```bash
docker pull registry.company.com/diabetes-dashboard:1.0.0
```

Then:

```bash
docker run -p 8501:8501 registry.company.com/diabetes-dashboard:1.0.0
```

This approach gives teams a consistent artifact.

---

# 8. Container registries

Companies commonly use registries such as:

- Docker Hub
- Amazon ECR
- Azure Container Registry
- Google Artifact Registry
- GitHub Container Registry
- Private company registries

Example image name:

```text
registry.company.com/data/diabetes-dashboard:1.4.2
```

The naming convention is usually:

```text
REGISTRY / PROJECT / IMAGE : TAG
```

Example:

```text
ghcr.io/company/diabetes-dashboard:1.4.2
```

---

# 9. Registry authentication

Private registries normally require authentication.

For example:

```bash
docker login registry.company.com
```

Then:

```bash
docker pull registry.company.com/diabetes-dashboard:1.4.2
```

In real companies, authentication is often integrated with:

- SSO
- cloud IAM
- service accounts
- CI/CD credentials
- short-lived tokens

Do NOT commit registry passwords or tokens to Git.

---

# 10. Environment variables and secrets

Applications commonly need configuration that should not be stored directly in the image.

Example:

```text
DATABASE_URL
API_KEY
MODEL_ENDPOINT
ENVIRONMENT
```

A local `.env` file might contain:

```text
ENVIRONMENT=development
DATABASE_URL=...
```

Run the container with:

```bash
docker run --env-file .env -p 8501:8501 diabetes-dashboard:local
```

For production, companies generally use a proper secret/configuration manager rather than committing `.env` files to Git.

Examples include:

- AWS Secrets Manager
- Azure Key Vault
- Google Secret Manager
- Kubernetes Secrets
- enterprise secret-management systems

Important:

> Never commit real passwords, API keys, tokens, or private credentials to Git.

---

# 11. Using Docker Compose

When an application has multiple services, companies often use Docker Compose for local development.

Example:

```text
Application
    |
    +-- Streamlit
    |
    +-- PostgreSQL
    |
    +-- Redis
```

A `compose.yaml` can define these services.

Start everything:

```bash
docker compose up
```

Run in the background:

```bash
docker compose up -d
```

Stop everything:

```bash
docker compose down
```

View running services:

```bash
docker compose ps
```

View logs:

```bash
docker compose logs
```

Follow logs:

```bash
docker compose logs -f
```

---

# 12. New device using Docker Compose

A common developer onboarding process is:

```bash
git clone <repository>
cd <repository>
```

Then:

```bash
docker compose up --build
```

The developer does not need to manually install every application dependency.

Docker builds the required images and starts the services.

This is one of the main reasons teams use containerization.

---

# 13. Typical company development workflow

A simplified workflow looks like:

```text
                    Git Repository
                         |
                         v
                  Developer changes
                         |
                         v
                       Commit
                         |
                         v
                       Push
                         |
                         v
                    CI/CD Pipeline
                         |
              +----------+----------+
              |                     |
           Tests                 Build
                                    |
                                    v
                              Docker Image
                                    |
                                    v
                              Security Scan
                                    |
                                    v
                           Container Registry
                                    |
                    +---------------+---------------+
                    |               |               |
                    v               v               v
                Development      Staging        Production
```

---

# 14. Development environment

A developer may use:

```bash
docker compose up
```

or:

```bash
docker run ...
```

The goal is fast local development.

---

# 15. Staging environment

After tests pass, the same Docker image can be deployed to staging.

For example:

```text
diabetes-dashboard:1.4.2
```

is deployed to:

```text
Staging
```

QA/testing can verify it.

The important principle is:

> Promote the same tested image rather than rebuilding different code for each environment.

---

# 16. Production environment

After approval, the same image can be deployed to production:

```text
registry.company.com/diabetes-dashboard:1.4.2
```

The production platform pulls that exact image.

Conceptually:

```text
Build once
    |
    v
Test image
    |
    v
Deploy same image
    |
    +----> Staging
    |
    +----> Production
```

This improves consistency and traceability.

---

# 17. Image tags and versions

Avoid relying only on:

```text
latest
```

for production deployments.

Prefer versioned tags:

```text
diabetes-dashboard:1.0.0
diabetes-dashboard:1.1.0
diabetes-dashboard:1.2.0
```

Or immutable commit-based tags:

```text
diabetes-dashboard:git-a81f92c
```

A production deployment might say:

```text
Running diabetes-dashboard:1.2.0
```

This makes it easier to know exactly what is deployed.

---

# 18. Updating the application on a new environment

Suppose version `1.2.0` is running.

A new version is released:

```text
1.3.0
```

The deployment process becomes:

```bash
docker pull registry.company.com/diabetes-dashboard:1.3.0
```

Then the platform starts the new container.

The old version may be kept temporarily:

```text
1.2.0
1.3.0
```

This makes rollback possible.

---

# 19. Rollback

If version `1.3.0` has a serious problem, the team can deploy the previous known-good image:

```text
diabetes-dashboard:1.2.0
```

The important benefit is that the old image is already built and stored.

You do not have to recreate the entire environment manually.

---

# 20. CI/CD example

A simplified CI/CD pipeline might perform:

```text
1. Developer pushes code
        |
2. CI starts
        |
3. Install/check dependencies
        |
4. Run unit tests
        |
5. Build Docker image
        |
6. Scan Docker image
        |
7. Push image to registry
        |
8. Deploy to staging
        |
9. Run integration tests
        |
10. Approval
        |
11. Deploy to production
```

A real organization may use:

- GitHub Actions
- GitLab CI/CD
- Jenkins
- Azure DevOps
- AWS CodePipeline
- other enterprise CI/CD platforms

---

# 21. What happens on a production server?

The production server does not necessarily need your source repository.

It can receive:

```text
Docker Image
```

from the registry.

For example:

```bash
docker pull registry.company.com/diabetes-dashboard:1.4.2
```

Then a container runtime/platform starts it.

Conceptually:

```text
Container Registry
        |
        | pull image
        v
Production infrastructure
        |
        v
Docker Container
        |
        v
Application
```

---

# 22. Docker vs Kubernetes in industry

Docker and Kubernetes are related but solve different problems.

Docker/container tools help create and run containers.

Kubernetes orchestrates containers at larger scale.

For a small project:

```text
Docker
   |
   v
1 application container
```

For a large system:

```text
                    Kubernetes
                        |
        +---------------+---------------+
        |               |               |
        v               v               v
    Container       Container       Container
    service A      service B       service C
```

You do NOT need Kubernetes just to Dockerize your Streamlit portfolio project.

---

# 23. The "new device" checklist

When joining a company or setting up a new machine:

### Install

```text
[ ] Git
[ ] Docker Desktop / Docker Engine
[ ] IDE
[ ] Company CLI tools if required
```

### Authenticate

```text
[ ] Git credentials / SSO
[ ] Container registry
[ ] Cloud account if required
```

### Get project

```bash
git clone <repository>
cd <repository>
```

### Choose the workflow

If the company provides a pre-built image:

```bash
docker pull <registry>/<image>:<tag>
```

If developers build locally:

```bash
docker build -t <image>:local .
```

### Run

```bash
docker run ...
```

or:

```bash
docker compose up
```

### Verify

```bash
docker ps
```

Check logs:

```bash
docker logs <container>
```

Test the application.

---

# 24. Important Docker commands for developers

### Images

List images:

```bash
docker images
```

Build:

```bash
docker build -t my-app:1.0 .
```

Pull:

```bash
docker pull my-app:1.0
```

Remove:

```bash
docker rmi my-app:1.0
```

### Containers

Run:

```bash
docker run my-app:1.0
```

Run in background:

```bash
docker run -d my-app:1.0
```

List running containers:

```bash
docker ps
```

List all containers:

```bash
docker ps -a
```

Stop:

```bash
docker stop <container>
```

Remove:

```bash
docker rm <container>
```

Logs:

```bash
docker logs <container>
```

Enter a running container:

```bash
docker exec -it <container> sh
```

---

# 25. The most important industry concept

Remember this:

```text
Code
  |
  v
Dockerfile
  |
  | docker build
  v
Docker Image
  |
  | docker push
  v
Container Registry
  |
  | docker pull
  v
New Environment
  |
  | docker run / platform deploy
  v
Container
  |
  v
Application
```

The **Dockerfile is the recipe**.

The **Docker image is the packaged artifact**.

The **container is the running instance**.

The **registry stores/distributes images**.

The **deployment platform runs the container**.

---

# 26. Recommended workflow for your Diabetes Prediction Dashboard

For your portfolio project, implement this progression:

```text
                    GitHub
                       |
                       v
             Diabetes Dashboard
                       |
                       v
                  Dockerfile
                       |
                       v
               Docker Build
                       |
                       v
          diabetes-dashboard:1.0
                       |
                       v
              Docker Hub / GHCR
                       |
                       v
             Deployment Platform
                       |
                       v
             Streamlit Application
```

Start locally:

```powershell
docker build -t diabetes-dashboard:1.0 .
```

Run:

```powershell
docker run -p 8501:8501 diabetes-dashboard:1.0
```

Then later add:

```text
GitHub
  +
Docker Registry
  +
CI/CD
  +
Cloud deployment
```

That gives you a realistic end-to-end portfolio project rather than only a Dockerfile.
