# System Design Basics

System design means choosing the parts of a system and how they connect so it stays fast and reliable when many people use it.

```mermaid
flowchart LR
    U(["Users"]) --> LB["Load balancer"]
    LB --> A1["App server 1"]
    LB --> A2["App server 2"]
    A1 --> C[("Cache")]
    A2 --> C
    A1 --> D[("Database")]
    A2 --> D
    A1 --> Q["Task queue"]
    Q --> W["Background worker"]
    W --> D
```

## Building blocks
| Part | Job |
|------|-----|
| Load balancer | Spreads requests across servers |
| Cache | Keeps frequent answers in fast memory |
| Database | Stores data permanently |
| Queue and workers | Do slow jobs (emails, reports) in the background |
| CDN | Serves images and files from locations near the user |

## Key ideas
- **Scalability**: handle more users by adding servers (horizontal) or a bigger server (vertical).
- **Latency vs throughput**: how fast one request is vs how many per second.
- **Availability**: keep working when a part fails, with copies (replicas).
- **Caching** trades freshness for speed; decide how long data may be stale.
