# SQLite Database

SQLite is a full SQL database stored in one file, built into Python.

## Steps
1. `connect()` opens or creates the file
2. `execute()` runs SQL
3. `commit()` saves changes
4. `fetchall()` reads results

Always pass values as `?` parameters. Never build SQL with f-strings, that causes SQL injection.
