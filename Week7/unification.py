
def apply_substitution(term, subst):
    if isinstance(term, str):
        while term in subst:
            term = subst[term]
        return term

    return (term[0],) + tuple(
        apply_substitution(arg, subst) for arg in term[1:]
    )


def occurs_check(var, term, subst):
    term = apply_substitution(term, subst)

    if var == term:
        return True

    if isinstance(term, tuple):
        return any(occurs_check(var, arg, subst) for arg in term[1:])

    return False


def unify(x, y, subst):
    x = apply_substitution(x, subst)
    y = apply_substitution(y, subst)

    if x == y:
        return subst

    if isinstance(x, str):
        if occurs_check(x, y, subst):
            return None
        subst[x] = y
        return subst

    if isinstance(y, str):
        if occurs_check(y, x, subst):
            return None
        subst[y] = x
        return subst

    if x[0] != y[0] or len(x) != len(y):
        return None

    for a, b in zip(x[1:], y[1:]):
        subst = unify(a, b, subst)

        if subst is None:
            return None

    return subst


def display_expression(expr):
    if isinstance(expr, str):
        return expr

    return expr[0] + "(" + ", ".join(
        display_expression(arg) for arg in expr[1:]
    ) + ")"


E1 = ("Eats", "x", "Apple")
E2 = ("Eats", "Riya", "y")

result = unify(E1, E2, {})

print("Expression 1:", display_expression(E1))
print("Expression 2:", display_expression(E2))

if result is not None:
    print("\nUnification Successful!")
    print("Substitution Set:")

    for var, value in result.items():
        print(var, "=", display_expression(value))

    print("\nUnified Expression:")
    print(display_expression(apply_substitution(E1, result)))
else:
    print("\nUnification Failed!")
