# SQL and Database Basics Interview Questions

### Q1. What is the difference between SQL and NoSQL?
SQL databases store related tables with a fixed schema and support joins and transactions. NoSQL databases (documents, key-value, graphs) trade some of that for flexibility and horizontal scaling.

### Q2. What are primary key and foreign key?
A primary key uniquely identifies a row. A foreign key points to a primary key in another table to link them.

### Q3. Explain the types of joins.
`INNER` returns matching rows only. `LEFT` keeps all left rows. `RIGHT` keeps all right rows. `FULL` keeps all rows from both.

### Q4. `WHERE` vs `HAVING`?
`WHERE` filters rows before grouping. `HAVING` filters groups after aggregation.

### Q5. What does `GROUP BY` do?
Groups rows with the same value so aggregates like `COUNT`, `SUM` and `AVG` work per group.

### Q6. What is normalisation?
Organising tables to reduce duplicate data. 1NF atomic values, 2NF no partial dependency on part of a key, 3NF no dependency between non-key columns.

### Q7. What is an index?
A data structure (usually a B-tree) that speeds up searches on a column at the cost of slower writes and more storage.

### Q8. What are ACID properties?
Atomicity, Consistency, Isolation, Durability. Rules that keep transactions reliable.

### Q9. `DELETE`, `TRUNCATE` and `DROP`?
`DELETE` removes rows (can use `WHERE`). `TRUNCATE` removes all rows quickly. `DROP` removes the whole table.

### Q10. How do you prevent SQL injection in Python?
Use parameterised queries, never string formatting.

```python
cur.execute("SELECT * FROM users WHERE name = ?", (name,))
```

### Q11. Find the second highest salary.
```sql
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

### Q12. Find duplicate emails.
```sql
SELECT email, COUNT(*) FROM users
GROUP BY email HAVING COUNT(*) > 1;
```
