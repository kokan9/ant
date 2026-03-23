def is_correct(s):
    if not s.startswith("for"):
        print("Error in for keyword usage")
        return

    sc = s.count(';')
    b1 = s.count('(')
    b2 = s.count(')')

    if sc != 2:
        print("\nSemicolon Error")
    elif s[-1] != ')':
        print("\nClosing parenthesis absent at end")
    elif len(s) > 4 and s[3] == ' ' and s[4] != '(':
        print("\nOpening parenthesis absent after for keyword")
    elif b1 != 1 or b2 != 1:
        print("\nParentheses Count Error")
    else:
        print("\nNo error")


# ---- TEST ----
is_correct("for(i = 10; i < 20; i++)")
is_correct("for i = 10; i < 20; i++)")