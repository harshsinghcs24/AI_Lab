
from itertools import product

models = []

print("TRUTH TABLE ENUMERATION")
print("Knowledge Base: (Q -> P) AND (P -> NOT Q) AND (Q OR R)\n")

print("P Q R | Q->P | NOT Q | P->NOT Q | Q OR R | KB")
print("-" * 57)

for P, Q, R in product([False, True], repeat=3):

    q_imp_p = (not Q) or P
    not_q = not Q
    p_imp_not_q = (not P) or not_q
    q_or_r = Q or R

    KB = q_imp_p and p_imp_not_q and q_or_r

    print(
        int(P), int(Q), int(R), " | ",
        int(q_imp_p), "   | ",
        int(not_q), "     | ",
        int(p_imp_not_q), "       | ",
        int(q_or_r), "      | ",
        int(KB)
    )

    if KB:
        models.append((P, Q, R))

print("\nMODELS WHERE KB IS TRUE:")

for model in models:
    print("P =", model[0], "Q =", model[1], "R =", model[2])

entails_R = all(R for P, Q, R in models)

entails_R_imp_P = all(
    (not R) or P for P, Q, R in models
)

entails_Q_imp_R = all(
    (not Q) or R for P, Q, R in models
)

print("\nENTAILMENT RESULTS")

print("1. Does KB entail R?")
print("YES" if entails_R else "NO")

print("\n2. Does KB entail R -> P?")
print("YES" if entails_R_imp_P else "NO")

print("\n3. Does KB entail Q -> R?")
print("YES" if entails_Q_imp_R else "NO")
