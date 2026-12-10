def secure_archive(f_name: str, action: str,
                   content: str = "") -> tuple[bool, str]:
    ok = True
    con = None
    err = None
    try:
        if action == "read":
            with open(f_name, "r") as f:
                con = f.read()
        elif action == "write":
            with open(f_name, "w") as f:
                f.write(content)
    except (FileNotFoundError, PermissionError) as e:
        ok = False
        err = e
    if action == "read":
        if ok:
            return ok, con
        else:
            return ok, str(err)
    else:
        if ok:
            return ok, "Content successfully written to file"
        else:
            return ok, "Content written failed"


if __name__ == "__main__":
    print("=== Cyber Archives Security ===")
    print()
    print("Using 'secure_archive' to read from a nonexistent file:")
    print(secure_archive("foo", "read"))
    print()
    print("Using 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("noread", "read"))
    print()
    print("Using 'secure_archive' to read from a regular file:")
    print(secure_archive("normal.txt", "read"))
    print()
    print("Using 'secure_archive' to write previous content to a new file:")
    print(secure_archive("newf", "write", "I am new file"))
