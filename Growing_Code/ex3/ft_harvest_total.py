def ft_harvest_total():
    res: int = 0
    i: int = 1
    while i <= 3:
        print(f"Day {i} harvest: ", end="")
        res += int(input())
        i += 1
    print(f"Total harvest: {res}")
