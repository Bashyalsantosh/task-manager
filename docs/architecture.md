# Task Manager: Architecture

## Functional Requirements
- User can add, list, complete and delete tasks

## Non-Functional Requirements
- Cost: $0 (Google Cloud Shell, no billing account)
- No secrets in Git
- App restarts automatically if a container crashes
- Rollback to the previous version is possible
- Basic metrics, logs and alerts

## Diagram
```mermaid
flowchart LR
  Dev[Developer] -->|git push| GH[GitHub]
  GH --> CI[GitHub Actions: test, scan, build]
  CI -->|image| REG[GHCR]
  subgraph K8s[kind cluster in Cloud Shell]
    ARGO[Argo CD] --> FE[Nginx]
    FE --> BE[FastAPI]
    BE --> DB[(PostgreSQL)]
    MON[Prometheus + Grafana] --> BE
  end
  User[Browser] -->|Web Preview| FE
  ARGO -->|reads manifests| GH
  REG -->|image pull| K8s
```

## API
| Method | Path | Purpose |
|---|---|---|
| GET | /api/tasks | List tasks |
| POST | /api/tasks | Create task |
| PATCH | /api/tasks/{id} | Complete task |
| DELETE | /api/tasks/{id} | Delete task |
| GET | /health | Health check |

## Limitations
- Single node: no high availability
- Cluster is temporary: database data can be lost
