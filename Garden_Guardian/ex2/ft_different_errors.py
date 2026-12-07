def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
        case 1:
            5 / 0
        case 2:
            open("non_exist_f")
        case 3:
            "text" + 5
        case _:
            return


def test_error_types(operation_number: int) -> None:
    print(f"Testing operation {operation_number}...")
    try:
        garden_operations(operation_number)
    except (ValueError, ZeroDivisionError, FileNotFoundError, TypeError) as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    else:
        print("Operation completed successfully")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types(0)
    test_error_types(1)
    test_error_types(2)
    test_error_types(3)
    test_error_types(4)
    print()
    print("All error types tested successfully!")
