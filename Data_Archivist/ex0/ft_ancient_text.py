import sys
import typing
from typing import IO


if __name__ == "__main__":
    args = sys.argv
    if len(args) == 1:
        print(f"Usage: {args[0]} <file>") 
    else:
        print("=== Cyber Archives Recovery ===")
        f_name = args[1]
        print(f"Accessing file '{f_name}'")
        try:
            file = open(f_name, "r")
        except (FileNotFoundError, PermissionError) as e:
            print(f"Error opening file '{f_name}': {e}")
        else:
            print("---")
            print(file.read())
            print("---")
            file.close()
            print(f"File '{f_name}'closed.")

