class Plant:
    def __init__(self, name: str, height: float, old: int):
        self._name = name
        self._height = height
        self._old = old

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._old

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._old} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, old: int, color: str):
        super().__init__(name, height, old)
        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._bloomed:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")

    def bloom(self) -> None:
        print(f"[asking the {self._name.lower()} to bloom]")
        self._bloomed = True
        self.show()


class Tree(Plant):
    def __init__(self, name: str, height: float, old: int,
                 trunk_diameter: float):
        super().__init__(name, height, old)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]")
        print(f"Tree {self._name} now produces a shade of {self._height:.1f}"
              f"cm long and {self._trunk_diameter:.1f}cm wide")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, old: int,
                 harvest_season: str, nutritional_value: int = 0):
        super().__init__(name, height, old)
        self._harvest_season = harvest_season
        self._nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self, grow_rate: float, days: int) -> None:
        self._height += grow_rate * days
        self._nutritional_value += days

    def age(self, days: int) -> None:
        self._old += days

    def grow_info(self, days: int) -> None:
        print(f"[make {self._name.lower()} grow and age for {days} days]")
        self.show()


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    rose.bloom()
    print()
    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    oak.produce_shade()
    print()
    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5, 10, "April")
    tomato.show()
    tomato.grow(2.1, 20)
    tomato.age(20)
    tomato.grow_info(20)
