def ft_water_reminder():
    print("Days since last watering: ", end="")
    watered_d: int = int(input())
    if watered_d >= 2:
        print("Water the plants!")
    else:
        print("Plants are fine")
