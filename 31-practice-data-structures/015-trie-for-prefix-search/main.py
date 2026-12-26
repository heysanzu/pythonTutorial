class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True

    def starts_with(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node:
                return []
            node = node[ch]
        words = []
        def collect(n, path):
            if "$" in n:
                words.append(prefix + path)
            for ch, child in n.items():
                if ch != "$":
                    collect(child, path + ch)
        collect(node, "")
        return sorted(words)

t = Trie()
for w in ("car", "card", "care", "cat", "dog", "dot"):
    t.insert(w)
print(t.starts_with("car"), t.starts_with("do"), t.starts_with("x"))
