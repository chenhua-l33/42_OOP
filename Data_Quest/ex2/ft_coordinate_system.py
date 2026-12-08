import math


def get_player_pos() -> tuple[float, float, float] | None:
    s = input("Enter new coordinates as floats in format 'x,y,z': ")
    temp_l = [0, 0, 0]
    i = 0
    si = 0
    start = 0
    n = len(s)
    wrong_para = ""
    while si < n and i < 3:
        if s[si] == ",":
            try:
                temp_l[i] = float(s[start:si])
            except ValueError:
                wrong_para = s[start:si]
            else:
                i += 1
            start = si + 1
        si += 1
    try:
        temp_l[i] = float(s[start:])
        i += 1
    except ValueError:
        wrong_para = s[start:si]
    if i == 3:
        return temp_l[0], temp_l[1], temp_l[2]
    elif i == 2:
        print(f"Error on parameter '{wrong_para}': "
              f"could not convert string to float: '{wrong_para}'")
    else:
        print("Invalid syntax")
    return


def calc_dist(point_fir: tuple[float, float, float],
              point_sec: tuple[float, float, float]) -> float:
    x1, y1, z1 = point_fir
    x2, y2, z2 = point_sec
    dist = math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
    return dist


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print()
    print("Get a first set of coordinates")
    get_player_pos()
    fir = get_player_pos()
    print(f"Got a first tuple: {fir}")
    print(f"It includes: X={fir[0]}, Y={fir[1]}, Z={fir[2]}")
    print(f"Distance to center: {calc_dist((0, 0, 0), fir):.4f}")
    print()
    print("Get a second set of coordinates")
    get_player_pos()
    sec = get_player_pos()
    print("Distance between the 2 sets of "
          "fcoordinates: {calc_dist(fir, sec):.4f}")
