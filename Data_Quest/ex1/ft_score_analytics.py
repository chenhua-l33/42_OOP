import sys


def parse_input(args: list[str]) -> None:
    invalid_exist = 0
    n = len(args)
    i = 1
    scores = []
    while i < n:
        try:
            scores = scores + [int(args[i])]
        except ValueError:
            invalid_exist += 1
            print(f"Invalid parameter: '{args[i]}'")
        i += 1
    if invalid_exist == n - 1 or n == 1:
        print(f"No scores provided. Usage: python3 {args[0]} "
              "<score1> <score2> ...")
    else:
        n = len(scores)
        s = sum(scores)
        highest = max(scores)
        lowest = min(scores)
        print(f"Scores processed: {scores}")
        print(f"Total players: {n}")
        print(f"Total score: {s}")
        print(f"Average score: {s / n:.1f}")
        print(f"High score: {highest}")
        print(f"Low score: {lowest}")
        print(f"Score range: {highest - lowest}")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    parse_input(sys.argv)
