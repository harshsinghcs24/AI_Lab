def alpha_beta(node, alpha, beta, maximizing, path=""):
    if isinstance(node, int):
        evaluated.append(node)
        return node, path

    best = float("-inf") if maximizing else float("inf")
    best_path = ""

    for i, child in enumerate(node):
        direction = "Left" if i == 0 else "Right"

        value, child_path = alpha_beta(
            child, alpha, beta, not maximizing,
            path + direction + " "
        )

        if maximizing:
            if value > best:
                best = value
                best_path = child_path

            alpha = max(alpha, best)

        else:
            if value < best:
                best = value
                best_path = child_path

            beta = min(beta, best)

        if alpha >= beta:
            for remaining in node[i + 1:]:
                collect_pruned(remaining)
            break

    return best, best_path


def collect_pruned(node):
    if isinstance(node, int):
        pruned.append(node)
    else:
        for child in node:
            collect_pruned(child)


tree = [
    [[10, 9], [14, 18]],
    [[5, 4], [50, 3]]
]

evaluated = []
pruned = []

value, path = alpha_beta(
    tree, float("-inf"), float("inf"), True
)

print("Optimal Root Value:", value)
print("Optimal Path:", path)
print("Evaluated Nodes:", evaluated)
print("Pruned Nodes:", pruned)
print("Total Evaluated Nodes:", len(evaluated))
print("Total Pruned Nodes:", len(pruned))
