import random


if __name__ == "__main__":
    print("=== Game Data Alchemist ===")
    print()
    names = ["Alice", "bob", "Charlie", "dylan",
             "Emma", "Gregory", "john", "kevin", "Liam"]
    print(f"Initial list of players: {names}")
    capital_names = [name.capitalize() for name in names]
    print(f"New list with all names capitalized: {capital_names}")
    only_capital = [name for name in names if name.capitalize() == name]
    print(f"New list of capitalized names only: {only_capital}")
    print()
    scores = {name: random.randint(1, 1000) for name in capital_names}
    print(f"Score dict: {scores}")
    avg_s = sum(scores.values()) / len(scores)
    print(f"Score average is {avg_s:.2f}")
    above_s = {name: scores[name] for name in scores if scores[name] > avg_s}
    print(f"High scores: {above_s}")
