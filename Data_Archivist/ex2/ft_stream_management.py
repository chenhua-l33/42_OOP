import sys


if __name__ == "__main__":
    args = sys.argv
    if len(args) == 1:
        print(f"Usage: {args[0]} <file>")
    else:
        print("=== Cyber Archives Recovery & Perservation ===")
        f_name = args[1]
        print(f"Accessing file '{f_name}'")
        try:
            file = open(f_name, "r")
        except (FileNotFoundError, PermissionError) as e:
            print(f"[STDERR] Error opening file '{f_name}': "
                  f"{e}", file=sys.stderr)
        else:
            print("---")
            new_f = []
            for line in file:
                print(line, end="")
                new_f += [line.rstrip("\n") + "#\n"]
            print("---")
            file.close()
            print(f"File '{f_name}' closed.")
            print()
            print("Transform data:")
            print("---")
            for line in new_f:
                print(line, end="")
            print("---")
            print("Enter new file name (or empty): ", end="")
            newf_name = input()
            if not newf_name:
                print("Not saving data.")
            else:
                try:
                    newf = open(newf_name, "w")
                    print(f"Saving data to {newf_name}")
                except (FileNotFoundError, PermissionError) as e:
                    print(f"[STDERR] Error opening file '{newf_name}': "
                          f"{e}", file=sys.stderr)
                    print("Data not saved")
                else:
                    for line in new_f:
                        newf.write(line)
                    newf.close()
                    print(f"Data saved in file {newf_name}")
