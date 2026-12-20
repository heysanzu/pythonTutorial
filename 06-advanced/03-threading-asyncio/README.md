# Concurrency: Threads and Asyncio

| Tool | Best for |
|------|----------|
| `threading` | waiting on I/O (network, disk) |
| `multiprocessing` | heavy CPU work (bypasses the GIL) |
| `asyncio` | thousands of I/O tasks in one thread |

The **GIL** lets only one thread run Python bytecode at a time, so threads do not speed up CPU-bound code.
