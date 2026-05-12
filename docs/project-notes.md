
# Cloud-Native DevSecOps & Threat Monitoring Platform

## Project Goal

Build a production-style cloud-native DevSecOps and threat monitoring platform using:

- Flask
- Docker
- AWS EC2
- GitHub Actions
- Linux
- JWT Authentication
- Security Scanning
- Honeypot Monitoring
- Streamlit Dashboard

### Purpose

- Learn DevOps + Cloud + Security practically
- Build a strong portfolio project
- Prepare for DevSecOps / Cloud Security / Infrastructure roles
- Practice production deployment workflows

---

# Day 1 — Environment & Project Setup

## Created Project Structure

### Commands

```bash
mkdir devsecops-threat-monitor
cd devsecops-threat-monitor

mkdir backend
mkdir dashboard
mkdir docs
mkdir -p .github/workflows
```

### Folder Purpose

| Folder | Purpose |
|---|---|
| backend/ | Flask backend application |
| dashboard/ | Threat monitoring dashboard |
| docs/ | Documentation and engineering notes |
| .github/workflows/ | CI/CD GitHub Actions pipelines |

### Learned

- How engineering repositories are structured
- Importance of separating backend, monitoring, and CI/CD logic

---

## Opened Project Using VS Code + WSL

### Command

```bash
code .
```

### Purpose

Used VS Code integrated with Ubuntu WSL for Linux-native development.

### Learned

- VS Code integrates directly with Linux environments through WSL
- WSL provides a real Linux development environment on Windows

---

## Created Backend Starter Files

### Commands

```bash
touch app.py
touch requirements.txt
touch Dockerfile
touch .env.example
touch README.md
```

### Purpose

Prepared backend structure before implementation.

### Learned

- Importance of initializing project structure early
- Production projects require organized configuration files

---

## Created Python Virtual Environment

### Commands

```bash
python3 -m venv venv
source venv/bin/activate
```

### Purpose

Created isolated Python environment for dependency management.

### Learned

- Virtual environments prevent dependency conflicts
- Python projects should isolate packages per project

---

## Installed Flask Dependencies

### Command

```bash
pip install flask flask-jwt-extended python-dotenv gunicorn
```

### Installed Packages

- Flask
- Flask-JWT-Extended
- python-dotenv
- gunicorn

### Package Purpose

| Package | Purpose |
|---|---|
| Flask | Backend API framework |
| Flask-JWT-Extended | JWT authentication handling |
| python-dotenv | Load environment variables |
| gunicorn | Production-grade WSGI server |

### Learned

- Difference between development and production servers
- Basic backend dependency management

---

## Generated requirements.txt

### Command

```bash
pip freeze > requirements.txt
```

### Purpose

Saved project dependencies for reproducible environments.

### Learned

- Python dependency version management
- Reproducible development environments

---

## Linux Path Troubleshooting

### Issue

Attempted to create notes file using incorrect relative path.

### Incorrect Command

```bash
touch docs/project-notes.md
```

### Correct Command

```bash
touch ../docs/project-notes.md
```

### Learned

- Relative paths in Linux
- Meaning of ".." directory traversal
- Parent directory navigation

---

# Concepts Learned So Far

- Linux directory navigation
- Relative paths
- Python virtual environments
- Dependency management
- Flask basics
- Production project structure
- WSL development workflow
- Markdown documentation basics

---

# Interview Revision Notes

## What is a virtual environment?

A Python virtual environment isolates project dependencies and prevents package conflicts between projects.

---

## Why use requirements.txt?

requirements.txt stores all dependencies and versions required to reproduce the same environment across systems.

---

## Why use WSL?

WSL provides a Linux environment inside Windows, allowing Linux-native development workflows without dual booting.

---

# Errors & Fixes Log

| Issue | Fix | Learned |
|---|---|---|
| Incorrect docs file path | Used ../docs/project-notes.md | Relative path navigation |
| Left project directory accidentally | Used cd command to re-enter backend folder | Linux directory structure |

---

# Next Steps

- Build Flask backend routes
- Add JWT configuration
- Create health-check API
- Dockerize application
- Deploy on AWS EC2
- Build CI/CD pipeline
- Add security scanning
- Implement honeypot monitoring
- Build monitoring dashboard


# Day 2 
---

# Built Initial Flask Backend

## Created app.py

### Features Added

- Flask application initialization
- JWT configuration
- Environment variable loading
- Home API route
- Health-check API route

---

## Implemented Health Check Endpoint

### Route

```text
/health
```

### Purpose

Health-check endpoints are used in production systems to verify server and application availability.

Used in:
- Load balancers
- Kubernetes
- CI/CD monitoring
- Cloud deployments

### Learned

- Basic API route creation
- JSON API responses
- Flask route decorators
- Production monitoring concepts

---

## Added Environment Variables

### File

```text
.env.example
```

### Purpose

Used to store sensitive configuration separately from application code.

### Learned

- Why secrets should not be hardcoded
- Environment variable management in backend systems

