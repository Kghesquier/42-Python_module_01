class SecurePlant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self._height = height
        self._age = age

    def set_height(self, value: int) -> None:
        if value >= 0:
            self._height = value
            print(f"Height updated: {self._height}cm [OK]")
        else:
            print(
                f"Invalid operation attempted: height {value}cm [REJECTED]"
            )
            print("Security: Negative height rejected\n")

    def get_height(self) -> int:
        return self._height

    def set_age(self, value: int) -> None:
        if value >= 0:
            self._age = value
            print(f"Age updated: {self._age} days [OK]\n")
        else:
            print(
                f"Invalid operation attempted: age {value} days [REJECTED]"
            )
            print("Security: Negative age rejected\n")

    def get_age(self) -> int:
        return self._age


def main() -> None:
    print("=== Garden Security System ===")
    plant = SecurePlant("Rose", 0, 0)
    print(f"Plant created: {plant.name}")
    plant.set_height(25)
    plant.set_age(30)
    plant.set_height(-5)
    print(
        f"Current plant: {plant.name} "
        f"({plant.get_height()}cm, {plant.get_age()} days)"
    )


if __name__ == "__main__":
    main()
