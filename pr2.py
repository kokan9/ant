states = ['q0','q1','q2','q3']
final = ['q1','q3']
alpha = ['a','b']

trans = {
 ('q0','a'):'q1', ('q0','b'):'q2',
 ('q1','a'):'q1', ('q1','b'):'q3',
 ('q2','a'):'q3', ('q2','b'):'q2',
 ('q3','a'):'q3', ('q3','b'):'q3'
}


# Step 1: mark pairs (final vs non-final)
table = {}
for i in range(len(states)):
    for j in range(i+1,len(states)):
        s1,s2 = states[i],states[j]
        table[(s1,s2)] = (s1 in final)!=(s2 in final)

# Step 2: check transitions
changed = True
while changed:
    changed = False
    for (s1,s2) in table:
        if table[(s1,s2)]: continue
        for a in alpha:
            t1 = trans[(s1,a)]
            t2 = trans[(s2,a)]
            if t1!=t2 and table.get((t1,t2),False):
                table[(s1,s2)] = True
                changed = True

# Step 3: print equivalent states
print("Equivalent states:")
for k,v in table.items():
    if not v:
        print(k)