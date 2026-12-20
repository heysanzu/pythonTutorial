# Logging

`print` is for users, `logging` is for developers. It adds levels, timestamps and can write to files.

Levels from least to most serious: `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.

- `basicConfig` sets the format and minimum level.
- Use `logging.getLogger(__name__)` inside modules.
- `logger.exception()` records a full traceback inside an `except` block.
