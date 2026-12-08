import sys


def parse_arg(args: list[str]) -> None:
    n = len(args)
    i = 1
    print(f"Program name: {args[0]}")
    if n == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {n - 1}")
        while i < n:
            print(f"Argument {i}: {args[i]}")
            i += 1
    print(f"Total arguments: {n}")


if __name__ == "__main__":
    print("=== Command Quest ===")
    args = sys.argv
    parse_arg(args)
