class Plant:
    def __init__(self, name: str, height: float, old: int, grow_rate: float):
        self.name = name
        self.height = height
        self.old = old
        self.grow_rate = grow_rate

    def grow(self) -> None:
        self.height += self.grow_rate

    def age(self) -> None:
        self.old += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.old} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30, 0.8)
    initial_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    days = 7
    for day in range(1, days + 1):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {rose.height - initial_height:.1f}cm")
