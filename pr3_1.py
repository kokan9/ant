# DFA: String starts and ends with 'a'

import random

# generate random string
s = ''.join(random.choice('ab') for _ in range(random.randint(1, 15)))
print(s)

# check condition
print("String Accepted" if s[0] == 'a' and s[-1] == 'a' else "String Rejected")