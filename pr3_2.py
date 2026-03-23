# DFA: L = { aⁿ bᵐ | n even, m ≥ 1 }

def is_accepted(s):
    state = 0

    for c in s:
        if state == 0:
            state = 1 if c == 'a' else 3 if c == 'b' else -1
        elif state == 1:
            state = 2 if c == 'a' else 4 if c == 'b' else -1
        elif state == 2:
            state = 1 if c == 'a' else 3 if c == 'b' else -1
        elif state == 3:
            state = 4 if c == 'a' else 3 if c == 'b' else -1
        else:
            return False

        if state == -1:
            return False

    return state == 3


# test string
s = "aaaaaabbbb"
print("STRING ACCEPTED" if is_accepted(s) else "STRING NOT ACCEPTED")