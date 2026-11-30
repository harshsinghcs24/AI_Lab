
def unify(pattern, fact, substitution=None):
    if substitution is None:
        substitution = {}

    if len(pattern) != len(fact):
        return None

    for p, f in zip(pattern, fact):
        if isinstance(p, str) and p.startswith("?"):
            if p in substitution:
                if substitution[p] != f:
                    return None
            else:
                substitution[p] = f
        elif p != f:
            return None

    return substitution


def apply_substitution(pattern, substitution):
    return tuple(
        substitution.get(item, item) if isinstance(item, str) else item
        for item in pattern
    )


def match_rule(premises, facts):
    results = [{}]

    for premise in premises:
        new_results = []

        for substitution in results:
            current = apply_substitution(premise, substitution)

            for fact in facts:
                new_substitution = unify(current, fact, substitution.copy())

                if new_substitution is not None:
                    new_results.append(new_substitution)

        results = new_results

        if not results:
            break

    return results


def forward_chaining(facts, rules, query):
    facts = set(facts)
    step = 1

    print("Initial Facts:")
    for fact in sorted(facts):
        print(fact)

    while True:
        new_facts = set()

        for premises, conclusion in rules:
            substitutions = match_rule(premises, facts)

            for substitution in substitutions:
                inferred = apply_substitution(conclusion, substitution)

                if inferred not in facts:
                    new_facts.add(inferred)

        if not new_facts:
            break

        print("\nStep", step, "- New Facts:")

        for fact in sorted(new_facts):
            print(fact)

        facts.update(new_facts)

        if query in facts:
            print("\nQuery Proved:", query)
            return True

        step += 1

    print("\nQuery Not Proved:", query)
    return False


facts = [
    ("American", "Robert"),
    ("Missile", "T1"),
    ("Owns", "A", "T1"),
    ("Enemy", "A", "America")
]

rules = [
    (
        [("Missile", "?x")],
        ("Weapon", "?x")
    ),
    (
        [("Missile", "?x"), ("Owns", "A", "?x")],
        ("Sells", "Robert", "?x", "A")
    ),
    (
        [("Enemy", "?x", "America")],
        ("Hostile", "?x")
    ),
    (
        [
            ("American", "?p"),
            ("Weapon", "?q"),
            ("Sells", "?p", "?q", "?r"),
            ("Hostile", "?r")
        ],
        ("Criminal", "?p")
    )
]

query = ("Criminal", "Robert")

result = forward_chaining(facts, rules, query)

if result:
    print("Result: Robert is a Criminal.")
else:
    print("Result: Robert is not proved to be a Criminal.")
