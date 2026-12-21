# REST API Design

REST uses URLs for **things** and HTTP methods for **actions**.

| Method | URL | Meaning | Success status |
|--------|-----|---------|----------------|
| GET | `/students` | list students | 200 |
| GET | `/students/7` | one student | 200 |
| POST | `/students` | create | 201 |
| PUT | `/students/7` | replace | 200 |
| DELETE | `/students/7` | delete | 204 |

## Rules
- Nouns in plural for URLs, no verbs: `/students`, not `/getStudents`.
- Use correct status codes: 404 not found, 400 bad input, 401 not logged in, 403 not allowed.
- Return JSON.
- Version the API: `/v1/students`.

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: POST /v1/students {"name": "Ana"}
    S-->>C: 201 Created {"id": 7, "name": "Ana"}
    C->>S: GET /v1/students/7
    S-->>C: 200 OK {"id": 7, "name": "Ana"}
```

The code simulates the routing logic without needing a web server.
