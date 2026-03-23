from nfa_core import NFA  
import copy


def single(s):
    n = NFA(); n.add_state(1, 1); n.add_transition(0, s, {1}); return n


def shift(n, k):
    n.states = {i+k for i in n.states}
    n.accept_states = {i+k for i in n.accept_states}
    n.transition_function = {(a+k, b): {i+k for i in v}
                             for (a, b), v in n.transition_function.items()}


def merge(a, b):
    a.accept_states, a.states = b.accept_states, a.states | b.states
    a.transition_function.update(b.transition_function)
    a.alphabet |= b.alphabet


def concat(a, b):
    shift(b, max(a.states))
    merge(a, b)
    return a


def union(a, b):
    n = NFA()
    a.accept_states = b.accept_states = set()
    shift(a, 1); merge(n, a)
    shift(b, max(n.states)+1); merge(n, b)
    n.add_transition(0, "", {1, min(b.states)})
    x = max(n.states)+1
    n.add_state(x, 1)
    n.add_transition(max(a.states), "", {x})
    n.add_transition(max(b.states), "", {x})
    return n


def star(n):
    n.accept_states = {}
    shift(n, 1); n.add_state(0)
    x = max(n.states)+1
    n.add_state(x, 1)
    n.add_transition(max(n.states)-1, "", {x})
    n.add_transition(0, "", {1, x})
    n.add_transition(max(n.states)-1, "", {0})
    return n


def plus(n): return concat(copy.deepcopy(n), star(n))
def qmark(n): return union(single(""), n)


def get_regex_nfa(r, ind=""):
    print(f"{ind}{ind}({r})")
    ind += "  "

    if "|" in r:
        i = r.find("|")
        return union(get_regex_nfa(r[:i], ind), get_regex_nfa(r[i+1:], ind))

    if "." in r:
        i = r.find(".")
        return concat(get_regex_nfa(r[:i], ind), get_regex_nfa(r[i+1:], ind))

    if "*" in r:
        i = r.find("*")
        a, b = r[:i], r[i+1:]
        k = star(get_regex_nfa(a, ind))
        return concat(k, get_regex_nfa(b, ind)) if b else k

    if "+" in r:
        i = r.find("+")
        a, b = r[:i], r[i+1:]
        k = plus(get_regex_nfa(a, ind))
        return concat(k, get_regex_nfa(b, ind)) if b else k

    if "?" in r:
        i = r.find("?")
        a, b = r[:i], r[i+1:]
        k = qmark(get_regex_nfa(a, ind))
        return concat(k, get_regex_nfa(b, ind)) if b else k

    return NFA() if not r else single(r) if len(r) == 1 else concat(
        get_regex_nfa(r[0], ind), get_regex_nfa(r[1:], ind)
    )