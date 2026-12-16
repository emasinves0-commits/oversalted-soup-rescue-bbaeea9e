"""Save the Oversalted Soup — a 120-word rescue plan for a salty pot."""

import os

PLAN = (
    "1. Ladle 2 cups salty broth into a jar; freeze later as seasoning. "
    "2. Add 2 cups hot unsalted water, 1 rinsed can white beans, "
    "1 cup frozen peas, 1 grated carrot. "
    "3. Simmer 8 minutes; taste. "
    "4. Still salty? Ladle out 1 more cup, replace with 1 cup hot water, "
    "simmer 3 minutes. "
    "5. Finish with 1 tbsp lemon juice, 1 tsp sugar, black pepper; "
    "serve with unsalted bread. "
    "Why: only removing salty liquid and adding unsalted volume truly "
    "lowers salt; acid and sweetness rebalance what remains."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
