from disjoint_set import DisjointSet


class DFA:
    def __init__(self):
        self.states = ['q0', 'q1', 'q2', 'q3']
        self.terminals = ['a', 'b']
        self.start = 'q0'
        self.final = ['q1', 'q3']

        self.trans = {
            ('q0', 'a'): 'q1', ('q0', 'b'): 'q2',
            ('q1', 'a'): 'q1', ('q1', 'b'): 'q3',
            ('q2', 'a'): 'q3', ('q2', 'b'): 'q2',
            ('q3', 'a'): 'q3', ('q3', 'b'): 'q3'
        }

    def minimize(self):
        s = sorted(self.states)

        table = {(a, b): ((a in self.final) != (b in self.final))
                 for i, a in enumerate(s) for b in s[i+1:]}

        changed = True
        while changed:
            changed = False
            for (a, b), mark in table.items():
                if mark: continue
                for t in self.terminals:
                    x, y = self.trans[(a, t)], self.trans[(b, t)]
                    if x != y and table.get(tuple(sorted((x, y))), False):
                        table[(a, b)] = True
                        changed = True
                        break

        ds = DisjointSet(self.states)
        for (a, b), mark in table.items():
            if not mark:
                ds.union(a, b)

        rep = {x: str(ds.find_set(x)) for x in self.states}

        self.states = list(set(rep.values()))
        self.start = rep[self.start]
        self.final = list({rep[x] for x in self.final})
        self.trans = {(rep[a], t): rep[b] for (a, t), b in self.trans.items()}

    def show(self):
        temp = {}
        for (s, t), v in self.trans.items():
            temp.setdefault((s, v), []).append(t)

        for k, v in temp.items():
            print(k, ":", v)


# ---- RUN ----
dfa = DFA()

print("=== BEFORE ===")
dfa.show()

dfa.minimize()

print("\n=== AFTER ===")
dfa.show()