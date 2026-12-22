const pythonRuntime = {
  worker: null,
  counter: 0,

  get() {
    if (!this.worker) this.worker = new Worker("js/pyodide-worker.js");
    return this.worker;
  },

  nextId() {
    return ++this.counter;
  },

  isLoaded() {
    return Boolean(this.worker);
  },

  kill() {
    if (!this.worker) return;
    this.worker.terminate();
    this.worker = null;
  }
};
