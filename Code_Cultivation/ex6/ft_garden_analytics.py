class Plant:
    class Statistics:
        def __init__(self):
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def inc_grow(self) -> None:
            self._grow_calls += 1

        def inc_age(self) -> None:
            self._age_calls += 1

        def inc_show(self) -> None:
            self._show_calls += 1

        def show(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

    def __init__(self, name: str, height: float, old: int):
        self._name = name
        self._height = height
        self._old = old
        self._stats = Plant.Statistics()

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._old

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    @staticmethod
    def check_age(days: int) -> bool:
        return days > 365

    def grow(self, grow_h: float, days: int = 0) -> None:
        self._stats.inc_grow()
        self._height += grow_h

    def age(self, days: int) -> None:
        self._stats.inc_age()
        self._old += days

    def show(self) -> None:
        self._stats.inc_show()
        print(f"{self._name}: {self._height:.1f}cm, {self._old} days old")

    def show_extra_stat(self) -> None:
        pass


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
        self._bloomed = True


class Seed(Flower):
    def __init__(self, name: str, height: float, old: int, color: str):
        super().__init__(name, height, old, color)
        self._seed = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seed}")

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42


class Tree(Plant):
    def __init__(self, name: str, height: float, old: int,
                 trunk_diameter: float):
        super().__init__(name, height, old)
        self._trunk_diameter = trunk_diameter
        self._shade_calls = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"[asking the {self._name.lower()} to produce shade]")
        self._shade_calls += 1
        print(f"Tree {self._name} now produces a shade of {self._height:.1f}"
              f"cm long and {self._trunk_diameter:.1f}cm wide")

    def show_extra_stat(self) -> None:
        print(f"{self._shade_calls} shade")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, old: int,
                 harvest_season: str):
        super().__init__(name, height, old)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self, grow_h: float, days: int = 0) -> None:
        super().grow(grow_h)
        self._nutritional_value += days


def show_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.show()
    plant.show_extra_stat()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print()

    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    show_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    show_statistics(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    show_statistics(oak)
    oak.produce_shade()
    show_statistics(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    show_statistics(sunflower)
    print()

    print("=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    show_statistics(unknown)
