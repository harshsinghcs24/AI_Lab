
def unify(a, b):
    if a[1] != b[1] or len(a) != len(b):
        return None

    subst = {}

    for x, y in zip(a[2:], b[2:]):
        x = subst.get(x, x)
        y = subst.get(y, y)

        if x == y:
            continue
        elif x.startswith("?"):
            subst[x] = y
        elif y.startswith("?"):
            subst[y] = x
        else:
            return None

    return subst


def substitute(literal, subst):
    return literal[:2] + tuple(
        subst.get(x, x) for x in literal[2:]
    )


def resolve(c1, c2):
    for a in c1:
        for b in c2:
            if a[0] != b[0]:
                subst = unify(a, b)

                if subst is not None:
                    remaining = (c1 - {a}) | (c2 - {b})

                    return {
                        substitute(lit, subst)
                        for lit in remaining
                    }

    return None


def display(clause):
    if not clause:
        return "{}"

    return " OR ".join(
        ("" if lit[0] else "NOT ") +
        lit[1] + "(" + ", ".join(lit[2:]) + ")"
        for lit in sorted(clause)
    )


KB = [
    {(False, "Food", "?x"),
     (True, "Likes", "John", "?x")},

    {(True, "Food", "Apple")},

    {(True, "Food", "Vegetables")},

    {(False, "Eats", "?y", "?z"),
     (True, "Killed", "?y"),
     (True, "Food", "?z")},

    {(True, "Eats", "Anil", "Peanuts")},

    {(True, "Alive", "Anil")},

    {(False, "Eats", "Anil", "?w"),
     (True, "Eats", "Harry", "?w")},

    {(True, "Killed", "?g"),
     (True, "Alive", "?g")},

    {(False, "Alive", "?k"),
     (False, "Killed", "?k")}
]

query = {(False, "Likes", "John", "Peanuts")}

print("Knowledge Base in CNF:")

for i, clause in enumerate(KB, 1):
    print(i, ":", display(clause))

print("\nNegated Query:", display(query))
print("\nResolution Steps:")

current = query
step = 1
visited = []

while current:
    found = False

    for clause in KB:
        result = resolve(current, clause)

        if result is not None and result not in visited:
            print("\nStep", step)
            print("Clause 1:", display(current))
            print("Clause 2:", display(clause))
            print("Resolvent:", display(result))

            visited.append(current)
            current = result
            step += 1
            found = True
            break

    if not found:
        break

if not current:
    print("\nEmpty clause obtained.")
    print("Query Proved: John likes Peanuts.")
else:
    print("\nQuery Not Proved.")
