class Plant:
    def __init__(self, name: str, height: int, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.days += 1

    def get_info(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")


def main() -> None:
    rose = Plant("Rose", 25, 30)
    initial_height = rose.height

    print("=== Day 1 ===")
    rose.get_info()

    for _ in range(6):
        rose.grow()
        rose.age()

    print("=== Day 7 ===")
    rose.get_info()

    print(f"Growth this week: +{rose.height - initial_height}cm")


if __name__ == "__main__":
    main()
