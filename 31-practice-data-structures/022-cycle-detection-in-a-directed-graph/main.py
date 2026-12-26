def has_cycle(graph):
    state = {}
    def dfs(n):
        state[n] = "visiting"
        for m in graph.get(n, []):
            if state.get(m) == "visiting" or (m not in state and dfs(m)):
                return True
        state[n] = "done"
        return False
    return any(n not in state and dfs(n) for n in graph)

print(has_cycle({"a": ["b"], "b": ["c"], "c": []}))
print(has_cycle({"a": ["b"], "b": ["c"], "c": ["a"]}))
