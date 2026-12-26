class Timer:
    def __enter__(self):
        print("start")
        return self

    def __exit__(self, kind, value, trace):
        print("finished, error:", kind.__name__ if kind else None)
        return True

with Timer():
    print("working")
with Timer():
    raise ValueError("oops")
