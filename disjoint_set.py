class DisjointSet:
    def __init__(self, items):
        self.ds = [[i] for i in set(items)]

    def _idx(self, x):
        for i, s in enumerate(self.ds):
            if x in s:
                return i

    def find(self, x):
        for s in self.ds:
            if x in s:
                return s

    def find_set(self, x):
        i = self._idx(x)
        return i + 1 if i is not None else None

    def union(self, a, b):
        i, j = self._idx(a), self._idx(b)
        if i != j:
            self.ds[i] += self.ds[j]
            del self.ds[j]

    def get(self):
        return self.ds