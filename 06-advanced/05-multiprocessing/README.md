# Multiprocessing

Threads share one interpreter lock, so CPU-heavy code does not get faster. Processes each have their own interpreter and run on separate cores.

- `multiprocessing.Pool` maps a function over many inputs.
- `concurrent.futures.ProcessPoolExecutor` is the modern, simpler interface.
- Arguments and results are pickled, so keep them small and simple.
- Guard the entry point with `if __name__ == "__main__":`.

Runs on your computer; browsers cannot start extra processes.
