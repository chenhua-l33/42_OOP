def input_temperature(temp_str: str) -> int:
    t = int(temp_str)
    if t < 0:
        raise ValueError(f"{t}°C is too cold for plants (min 0°C)")
    if t > 40:
        raise ValueError(f"{t}°C is too hot for plants (max 40°C)")
    return t


def test_temperature(temp_str: str) -> None:
    try:
        print(f"Input data is '{temp_str}'")
        t = input_temperature(temp_str)
    except ValueError as e:
        print(f"Caught input_temperature error: {e}")
    else:
        print(f"Temperature is now {t}°C")
    print()


if __name__ == "__main__":
    print("=== Garden Temperature Checker ===")
    print()
    test_temperature("25")
    test_temperature("abc")
    test_temperature("100")
    test_temperature("-50")
    print("All tests completed - program didn't crash!")
