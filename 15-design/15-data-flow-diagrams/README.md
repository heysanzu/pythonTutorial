# Data Flow Diagrams (DFD)

A DFD shows how **data** moves through a system, not the order of steps. It is common in college projects and requirement documents.

## Symbols
- Rectangle: external entity (a person or system outside yours)
- Rounded box: process (something that transforms data)
- Open box or cylinder: data store
- Arrow: data flow, with a label of what moves

## Level 0: online library
```mermaid
flowchart LR
    M(["Member"]) -->|search request| P(("Library system"))
    P -->|book details| M
    M -->|borrow request| P
    L(["Librarian"]) -->|new books| P
    P -->|overdue report| L
    P <-->|read and write| DB[("Book and member records")]
```

## Level 1: borrowing
```mermaid
flowchart LR
    M(["Member"]) -->|request| P1("1 Check membership")
    P1 -->|valid member| P2("2 Check availability")
    P2 -->|available| P3("3 Issue book")
    P3 -->|receipt| M
    P1 <--> D1[("Members")]
    P2 <--> D2[("Books")]
    P3 --> D3[("Loans")]
```
