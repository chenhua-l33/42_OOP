class GardenError(Exception):
    def __init__(self, message: str | None = None):
        super().__init__("Unknown garden error"
                         if message is None else message)


class PlantError(GardenError):
    def __init__(self, plant: str | None = None):
        super().__init__(f"The {plant} plant is wilting!" if plant
                         else "unknown plant error")


class WaterError(GardenError):
    def __init__(self, message: str = "Not enough water in the tank!"):
        super().__init__(message)


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        raise PlantError("tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}")
    print()
    print("Testing WaterError...")
    try:
        raise WaterError()
    except WaterError as e:
        print(f"Caught WaterError: {e}")
    print()
    print("Testing catching all garden errors...")
    for err in (PlantError("tomato"), WaterError()):
        try:
            raise err
        except GardenError as e:
            print(f"Caught GardenError: {e}")
    print()
    print("All custom error types work correctly!")
