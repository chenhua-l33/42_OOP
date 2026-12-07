class GardenError(Exception):
    def __init__(self, message: str | None = None):
        super().__init__("Unknown garden error"
                         if message is None else message)


class PlantError(GardenError):
    def __init__(self, plant: str | None = None):
        super().__init__(f"Invalid plant name to water: '{plant}'.. "
                         f"ending tests and returning to main")


def water_plant(plant_name: str) -> None:
    print(f"Watering {plant_name.capitalize()}: ", end="")
    if plant_name == plant_name.capitalize():
        print("[OK]")
    else:
        raise PlantError(plant_name)


def test_water_system(plants: list[str]) -> None:
    print("Opening watering system")
    try:
        for plant in plants:
            water_plant(plant)
    except PlantError as e:
        print(f"Caught {e.__class__.__name__}: {e}")
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===")
    print()
    valid_plants = ["Tomato", "Lettuce", "Carrots"]
    invalid_plants = ["Tomato", "lettuce", "Carrots"]
    print("Testing valid plants...")
    test_water_system(valid_plants)
    print()
    print("Testing invalid plants...")
    test_water_system(invalid_plants)
    print()
    print("Cleanup always happens, even with errors!")
