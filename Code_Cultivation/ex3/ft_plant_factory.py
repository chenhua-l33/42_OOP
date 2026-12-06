class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


if __name__ == "__main__":
    plants = [Plant("Rose", 25, 30), Plant("Oak", 200, 365),
              Plant("Sunflower", 80, 45), Plant("Cactus", 15, 120),
              Plant("Fern", 15, 120)]
    print("=== Plant Factory Output ===")
    for p in plants:
        print("Created: ", end="")
        p.show()
