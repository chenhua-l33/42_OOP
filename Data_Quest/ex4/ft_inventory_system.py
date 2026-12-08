import sys


def display_inventory(args: list[str]) -> dict[str, int]:
    i = 1
    n = len(args)
    inventory = {}
    while i < n:
        j = 0
        m = len(args[i])
        key = None
        value = None
        ok = True
        while j < m:
            if args[i][j] == ":":
                key = args[i][:j]
                if key in inventory:
                    print(f"Redundant item '{key}' - discarding")
                else:
                    try:
                        value = int(args[i][j+1:])
                    except ValueError as e:
                        ok = False
                        print(f"Quantity error for '{key}': {e}")
            j += 1
        if key in inventory or ok == False:
            pass
        elif value is None:
            print(f"Error - invalid parameter '{args[i]}'")
        else:
            inventory[key] = value
        i += 1
    print(f"Got inventory: {inventory}")
    print(f"Item list: {list(inventory.keys())}")
    s_items = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {s_items}")
    max_k = None
    max_v = float('-inf')
    min_k = None
    min_v = sys.maxsize
    for item in inventory:
        quantity = inventory[item]
        print(f"Item {item} represents {quantity / s_items * 100:.1f}%")
        if quantity > max_v:
            max_v = quantity
            max_k = item
        if quantity < min_v:
            min_v = quantity
            min_k = item
    print(f"Item most abundant: {max_k} with quantity {max_v}")
    print(f"Item least abundant: {min_k} with quantity {min_v}")
    return inventory


if __name__ == "__main__":
    print("=== Inventory System Analysis ===")
    inventory = display_inventory(sys.argv)
    inventory.update({"magic_item":1})
    print(f"Updated inventory: {inventory}")
