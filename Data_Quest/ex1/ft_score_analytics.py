import sys

def parse_input(args: list[str]) -> None:
    for arg in args:
        try:
            arg = int(arg)
        except ValueError as e:
            print(f"Invalid parameter: '{arg}'")
    print(f"No scores provided. Usage: python3 {args[0]} "
          "<score1> <score2> ...")


if __name__ == "__main__":
    print("=== Player Score Analytics ===")
