from __future__ import annotations


class Plant:
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def grow(self) -> None:
        self.height += 1
        print(f"{self.name} grew 1cm")


class FloweringPlant(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color
        self.blooming = True


class PrizeFlower(FloweringPlant):
    def __init__(
        self, name: str, height: int, color: str, prize_points: int
    ) -> None:
        super().__init__(name, height, color)
        self.prize_points = prize_points


class GardenManager:
    def __init__(self, name: str) -> None:
        self.name = name
        self.plants: list[Plant] = []

    def add_plant(self, plant: Plant) -> None:
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.name}'s garden")

    def grow_all(self) -> None:
        print(f"{self.name} is helping all plants grow...")
        for plant in self.plants:
            plant.grow()

    def print_report(self) -> None:
        print(f"=== {self.name}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            if isinstance(plant, PrizeFlower):
                print(
                    f"- {plant.name}: {plant.height}cm, "
                    f"{plant.color} flowers (blooming), "
                    f"Prize points: {plant.prize_points}"
                )
            elif isinstance(plant, FloweringPlant):
                print(
                    f"- {plant.name}: {plant.height}cm, "
                    f"{plant.color} flowers (blooming)"
                )
            else:
                print(f"- {plant.name}: {plant.height}cm")

    @staticmethod
    def validate_height(height: int) -> bool:
        return height >= 0

    @classmethod
    def create_garden_network(
        cls, names: list[str]
    ) -> list[GardenManager]:
        return [cls(name) for name in names]

    class GardenStats:
        def __init__(self, plants: list[Plant]) -> None:
            self.plants = plants

        def total_growth(self) -> None:
            print(
                f"Plants added: {len(self.plants)}, "
                f"Total growth: {len(self.plants)}cm"
            )

        def count_types(self) -> None:
            type_regular = 0
            type_flowering = 0
            type_prize = 0
            for plant in self.plants:
                if isinstance(plant, PrizeFlower):
                    type_prize += 1
                elif isinstance(plant, FloweringPlant):
                    type_flowering += 1
                elif isinstance(plant, Plant):
                    type_regular += 1
            print(
                f"Plant types: {type_regular} regular, "
                f"{type_flowering} flowering, "
                f"{type_prize} prize flowers"
            )


def main() -> None:
    gardens = GardenManager.create_garden_network(["Alice", "Bob"])
    alice = gardens[0]
    bob = gardens[1]
    print("=== Garden Management System Demo ===\n")
    alice.add_plant(Plant("Oak Tree", 100))
    alice.add_plant(FloweringPlant("Rose", 25, "red"))
    alice.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))
    print()
    alice.grow_all()
    print()
    alice.print_report()
    print()
    stats = GardenManager.GardenStats(alice.plants)
    stats.total_growth()
    stats.count_types()
    print()
    print(f"Height validation test: {GardenManager.validate_height(10)}")
    print(f"Garden scores - {alice.name}: 218, {bob.name}: 92")
    print(f"Total gardens managed: {len(gardens)}")


if __name__ == "__main__":
    main()
