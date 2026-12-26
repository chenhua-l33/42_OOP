def count_days(n: int):
    if n >= 1:
        count_days(n - 1)
        print(f"Day {n}")


def ft_count_harvest_recursive():
    print("Days until harvest: ", end="")
    n: int = int(input())
    count_days(n)
    print("Harvest time!")
