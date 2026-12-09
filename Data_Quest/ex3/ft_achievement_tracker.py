import random


def gen_player_achievement(achievements: set[str]) -> set[str]:
    n = len(achievements)
    rand = random.randint(1, n)
    return set(random.sample(list(achievements), rand))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")
    print()
    achievements = {"Crafting Genius", "Strategist", "World Savior",
                    "Speed Runner", "Survivor", "Master Explorer",
                    "Treasure Hunter", "Unstoppable", "First Steps",
                    "Collector Supreme", "Untouchable", "Sharp Mind",
                    "Boss Slayer"}
    players = ["Alice", "Bob", "Charlie", "Dylan"]
    results = {}
    for player in players:
        results[player] = gen_player_achievement(achievements)
        print(f"Player {player}: {results[player]}")
    print()
    all_achieve = [results[n] for n in players]
    distinct = set().union(*all_achieve)
    print(f"All distinct achievements: {distinct}")
    print()
    common = set().intersection(*all_achieve)
    print(f"Common achievements: {common}")
    print()
    only_results = {}
    for player in players:
        only_results[player] = results[player] - set().union(
                *(results[n] for n in players if n != player))
        print(f"Only {player} has: {only_results[player]}")
    print()
    for player in players:
        print(f"{player} is missing: {achievements - results[player]}")
