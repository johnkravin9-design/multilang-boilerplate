# MultiLang-Boilerplate

🚀 **Production-ready multi-language monorepo generator** - One command creates complete tech stacks with Shell, Python, Java, Web, Docker, CI/CD!

[![PyPI](https://badge.fury.io/py/multilang-boilerplate.svg)](https://pypi.org/project/multilang-boilerplate/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## Why MultiLang-Boilerplate?

Stop wasting weeks on project setup! Generate:
- ✅ **Multi-language services** (Python FastAPI, Java Spring Boot, Node Express)
- ✅ **Modern web frontend** (React/Vue/Vanilla)
- ✅ **Shell automation scripts**
- ✅ **Docker containers** for all services
- ✅ **CI/CD pipelines** (GitHub Actions)
- ✅ **Database setup** (Postgres/Redis)
- ✅ **Testing frameworks** pre-configured

## Quick Start

```bash
# Install
pip install multilang-boilerplate

# Generate project
mlboil --project-name my-awesome-app --languages python web shell java

# Start everything
cd my-awesome-app
docker-compose up -d

# Access services
# Frontend: http://localhost:3000
# Python API: http://localhost:8000
# Java API: http://localhost:8080
