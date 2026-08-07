# Docker: New Device / New Environment — Essential Steps

## 1. Project should contain

```text
project/
├── app.py
├── requirements.txt
├── Dockerfile
└── .dockerignore
```

The **Dockerfile** defines how the application environment is created.

---

## 2. On a new machine

Install:

- Git
- Docker Desktop (Windows/macOS) or Docker Engine (Linux)

Verify Docker:

```bash
docker --version
docker info
```

---

## 3. Get the project

```bash
git clone <repository-url>
cd <project>
```

---

## 4. Two common industry approaches

### A. Build the image on the new machine

```bash
docker build -t my-app:1.0 .
```

Then run it:

```bash
docker run -p 8501:8501 my-app:1.0
```

For a Streamlit app, open:

```text
http://localhost:8501
```

### B. Pull an already-built image

In many companies, CI/CD builds and pushes the image to a container registry.

```text
Developer
   ↓
Git push
   ↓
CI/CD
   ↓
Docker build
   ↓
Container Registry
```

On the new environment:

```bash
docker login <registry>
docker pull <registry>/my-app:1.0
docker run -p 8501:8501 <registry>/my-app:1.0
```

---

## 5. The important industry concept

```text
Dockerfile
    ↓ docker build
Docker Image
    ↓ docker push
Container Registry
    ↓ docker pull
New Environment
    ↓ docker run
Container
    ↓
Application
```

### Remember

- **Dockerfile** = recipe
- **Image** = packaged application + dependencies
- **Container** = running image
- **Registry** = stores/distributes images

The main advantage is:

> The same Docker image can be moved from development → testing → staging → production without manually recreating the application's environment.

---

## 6. For your Diabetes Prediction Dashboard

Recommended flow:

```text
GitHub
   ↓
Dockerfile
   ↓
Docker Image
   ↓
Docker Registry
   ↓
Cloud / Server
   ↓
Streamlit Dashboard
```

Local test:

```bash
docker build -t diabetes-dashboard:1.0 .
docker run -p 8501:8501 diabetes-dashboard:1.0
```

Later, add a registry and CI/CD so the image can be automatically built and deployed.
