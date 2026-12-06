class Plant:
    def __init__(self, name: str, height: float, old: int):
        self._name = name
        self.set_height(height)
        self.set_age(old)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._old

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {height:.0f}cm")

    def set_age(self, old: int) -> None:
        if old < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._old = old
            print(f"Age updated: {old} days")

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._old} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print()
    rose.set_height(-20)
    rose.set_age(-5)
    print()
    print("Current state: ", end="")
    rose.show()
