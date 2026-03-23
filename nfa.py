from nfa_utils import get_regex_nfa
import time


class NFA:
    def __init__(self):
        self.alphabet, self.states = set(), {0}
        self.transition_function, self.accept_states = {}, set()
        self.in_states = {0}

    def add_state(self, s, acc=False):
        self.states.add(s)
        if acc: self.accept_states.add(s)

    def add_transition(self, f, sym, t):
        self.transition_function[(f, sym)] = t
        if sym: self.alphabet.add(sym)

    def is_accepting(self):
        return bool(self.in_states & self.accept_states)

    def __str__(self):
        return ("NFA:\nAlphabet: {}\nStates: {}\nTransition Function: \n {} \n"
                "Accept States: {}\nIn states: {}\nAccepting: {}\n").format(
            self.alphabet, self.states, self.transition_function,
            self.accept_states, self.in_states,
            "Yes" if self.is_accepting() else "No"
        )


# ---- RUN ----
regex = input("Enter the regex pattern \n>").lower()
print("Given Regex pattern:", regex, "\nBuilding NFA ")

t = time.time()
nfa = get_regex_nfa(regex)
print("\nBuilt NFA in {:.3f} ms.\n".format((time.time() - t) * 1000))
print(nfa)