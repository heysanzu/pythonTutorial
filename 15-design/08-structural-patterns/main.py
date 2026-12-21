class LegacyPrinter:
    def old_print(self, text):
        return f"[legacy] {text}"

class PrinterAdapter:
    def __init__(self, legacy):
        self.legacy = legacy

    def print(self, text):
        return self.legacy.old_print(text)

print(PrinterAdapter(LegacyPrinter()).print("hello"))

class Amplifier:
    def on(self): return "amp on"

class Screen:
    def down(self): return "screen down"

class HomeTheatre:
    def __init__(self):
        self.parts = [Amplifier(), Screen()]

    def watch_movie(self):
        return [call() for call in (self.parts[0].on, self.parts[1].down)]

print(HomeTheatre().watch_movie())

class SlowData:
    def load(self):
        print("loading from disk...")
        return [1, 2, 3]

class CachedProxy:
    def __init__(self):
        self._real = SlowData()
        self._cache = None

    def load(self):
        if self._cache is None:
            self._cache = self._real.load()
        return self._cache

proxy = CachedProxy()
print(proxy.load())
print(proxy.load())
