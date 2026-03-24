class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    def __init__(
        self, name: str, height: int, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!\n")


class Tree(Plant):
    def __init__(
        self, name: str, height: int, age: int, trunk_diameter: int
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"{self.name} provides 78 square meters of shade\n")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: int,
        age: int,
        harvest_season: str,
        nutritional_value: str,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


def main() -> None:
    flowers_data = [
        ("Rose", 25, 30, "red"),
        ("Tulip", 15, 17, "pink"),
    ]

    trees_data = [
        ("Oak", 500, 1825, 50),
        ("Maple", 1700, 2000, 70),
    ]

    vegetables_data = [
        ("Tomato", 80, 90, "summer", "vitamin C"),
        ("Carrot", 10, 30, "autumn", "vitamin D"),
    ]

    print("=== Garden Plant Types ===\n")
    for data in flowers_data:
        flower = Flower(data[0], data[1], data[2], data[3])
        print(
            f"{flower.name} (Flower):"
            f" {flower.height}cm, {flower.age} days, {flower.color} color"
        )
        flower.bloom()

    for data in trees_data:
        tree = Tree(data[0], data[1], data[2], data[3])
        print(
            f"{tree.name} (Tree): {tree.height}cm,"
            f" {tree.age} days, {tree.trunk_diameter}cm diameter"
        )
        tree.produce_shade()

    for data in vegetables_data:
        vegetable = Vegetable(data[0], data[1], data[2], data[3], data[4])
        print(
            f"{vegetable.name} (Vegetable): {vegetable.height}cm,"
            f" {vegetable.age} days, "
            f"{vegetable.harvest_season} harvest\n"
            f"{vegetable.name} is rich in {vegetable.nutritional_value}\n"
        )


if __name__ == "__main__":
    main()
