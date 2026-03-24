class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


def main() -> None:
    plants_data = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120),
    ]
    plants = []

    print("=== Plant Factory Output ===")
    for data in plants_data:
        new = Plant(data[0], data[1], data[2])
        plants.append(new)
        print(f"Created: {new.name} ({new.height}cm, {new.age} days)")
    print()
    print(f"Total plants created: {len(plants)}")


if __name__ == "__main__":
    main()
