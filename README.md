# Event Flow App (Microservices)

Event Flow App is a simple event-driven microservices application built using Python and Redis.

## Architecture

User → API Service → Redis Queue → Processor Service → Notification Service

## Services

### Event API Service
Receives events via REST API and pushes them to Redis queue.

### Event Processor Service
Processes events from Redis queue.

### Notification Service
Sends notifications after event processing.

## Tech Stack

- Python (FastAPI)
- Redis
- Docker
- Kubernetes
- Jenkins CI/CD
- Amazon EKS
- Amazon ECR

## Microservices

- event-api-service
- event-processor-service
- notification-service

## Future DevOps Integrations

- Jenkins CI Pipeline
- SonarQube Code Scan
- Trivy Security Scan
- Docker Image Build
- Push to Amazon ECR
- Deploy to Amazon EKS
- GitOps using ArgoCD