# ER Diagrams and Database Design

An Entity Relationship diagram shows tables, their columns and the relationships between them.

```mermaid
erDiagram
    STUDENT ||--o{ ENROLLMENT : makes
    COURSE ||--o{ ENROLLMENT : has
    TEACHER ||--o{ COURSE : teaches

    STUDENT {
        int id PK
        string name
        string email
    }
    COURSE {
        int id PK
        string title
        int teacher_id FK
    }
    TEACHER {
        int id PK
        string name
    }
    ENROLLMENT {
        int student_id FK
        int course_id FK
        int marks
    }
```

## Relationship symbols
- `||--o{` one to many: one student has many enrollments
- A many-to-many relationship (students and courses) becomes a **junction table** (`ENROLLMENT`).

## Design tips
1. Every table gets a primary key.
2. Store each fact once (normalisation) and link with foreign keys.
3. Choose clear names, singular for tables.
4. Add indexes on columns you search often.
