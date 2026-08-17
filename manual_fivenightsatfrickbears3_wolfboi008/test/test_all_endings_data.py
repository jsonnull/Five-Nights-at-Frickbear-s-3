import importlib.util
import json
from pathlib import Path
import sys
from types import ModuleType, SimpleNamespace
import unittest


PACKAGE_ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = PACKAGE_ROOT / "data"


def load_json(name: str):
    with (DATA_ROOT / name).open(encoding="utf-8") as data_file:
        return json.load(data_file)


def load_world_hooks():
    """Load hooks/World.py with minimal AP stubs for isolated hook tests."""
    package_name = "_all_endings_test_world"

    package = ModuleType(package_name)
    package.__path__ = [str(PACKAGE_ROOT)]
    hooks_package = ModuleType(f"{package_name}.hooks")
    hooks_package.__path__ = [str(PACKAGE_ROOT / "hooks")]
    sys.modules[package_name] = package
    sys.modules[f"{package_name}.hooks"] = hooks_package

    base_classes = ModuleType("BaseClasses")
    for class_name in ("MultiWorld", "CollectionState", "Item"):
        setattr(base_classes, class_name, type(class_name, (), {}))
    sys.modules["BaseClasses"] = base_classes

    worlds = ModuleType("worlds")
    auto_world = ModuleType("worlds.AutoWorld")
    auto_world.World = type("World", (), {})
    worlds.AutoWorld = auto_world
    sys.modules["worlds"] = worlds
    sys.modules["worlds.AutoWorld"] = auto_world

    for module_name, attributes in {
        "Items": {"ManualItem": type("ManualItem", (), {})},
        "Locations": {"ManualLocation": type("ManualLocation", (), {})},
        "Data": {
            "game_table": {},
            "item_table": [],
            "location_table": [],
            "region_table": {},
        },
        "Helpers": {
            "is_option_enabled": lambda *args: False,
            "get_option_value": lambda *args: 0,
            "format_state_prog_items_key": lambda *args: "",
            "ProgItemsCat": type("ProgItemsCat", (), {}),
            "remove_specific_item": lambda *args: None,
        },
    }.items():
        stub = ModuleType(f"{package_name}.{module_name}")
        for attribute_name, value in attributes.items():
            setattr(stub, attribute_name, value)
        sys.modules[stub.__name__] = stub

    module_name = f"{package_name}.hooks.World"
    spec = importlib.util.spec_from_file_location(
        module_name,
        PACKAGE_ROOT / "hooks" / "World.py",
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module


class AllEndingsDataTest(unittest.TestCase):
    def test_all_endings_is_the_sixth_victory_goal(self):
        locations = load_json("locations.json")
        victory_names = [
            location["name"]
            for location in locations
            if location.get("victory")
        ]

        self.assertEqual(
            victory_names,
            [
                "Slacker Route Ending",
                "Evil Route Ending",
                "Money Route Ending",
                "Good Route Ending",
                "Ultimate Route Ending",
                "All Endings",
            ],
        )

    def test_all_endings_requires_every_route(self):
        locations = load_json("locations.json")
        items = load_json("items.json")
        all_endings = next(
            location for location in locations if location["name"] == "All Endings"
        )

        required_items = {
            "Hatchet",
            "Springtrap",
            "Parts and Service Key",
            "Lefty",
            "395248",
            "Scrap Baby",
            "Locked Box Code",
            "Molten Freddy",
            "Progressive Present",
            "Freddy Mask",
            "Bonnie Mask",
            "Chica Mask",
            "Foxy Mask",
            "Talbert's Files",
        }
        item_names = {item["name"] for item in items}

        self.assertLessEqual(required_items, item_names)
        for item_name in required_items:
            count = ":4" if item_name == "Progressive Present" else ""
            self.assertIn(f"|{item_name}{count}|", all_endings["requires"])

        fifth_salvage_category = (
            "Circus Baby's Entertainment & Rentals Animatronics"
        )
        fifth_salvage_items = [
            item
            for item in items
            if fifth_salvage_category in item.get("category", [])
        ]
        self.assertGreaterEqual(len(fifth_salvage_items), 4)
        self.assertIn(
            f"|@{fifth_salvage_category}:4|",
            all_endings["requires"],
        )

    def test_all_endings_can_reach_every_night_and_fifth_salvage(self):
        regions = load_json("regions.json")

        for region_name in ("Night 2", "Night 3", "Night 4", "Night 5"):
            self.assertIn(
                "{YamlCompare(goal = 5)}",
                regions[region_name]["requires"],
            )

        fifth_salvage_rule = regions["Salvage 5 Done"]["requires"]
        self.assertIn("{YamlCompare(goal = 2)}", fifth_salvage_rule)
        self.assertIn("{YamlCompare(goal = 5)}", fifth_salvage_rule)

    def test_all_endings_forces_lunatic_logic_and_enables_fifth_salvage(self):
        world_hooks = load_world_hooks()
        world = SimpleNamespace(
            options=SimpleNamespace(
                goal=SimpleNamespace(value=world_hooks.ALL_ENDINGS_GOAL),
                difficulty=SimpleNamespace(value=0),
                salvage_5=SimpleNamespace(value=False),
            )
        )

        world_hooks.before_create_regions(world, None, 1)

        self.assertEqual(
            world.options.difficulty.value,
            world_hooks.LUNATIC_DIFFICULTY,
        )
        self.assertTrue(world.options.salvage_5.value)

    def test_existing_goals_keep_their_configured_difficulty(self):
        world_hooks = load_world_hooks()

        for goal, fifth_salvage_enabled in (
            (world_hooks.MONEY_ROUTE_GOAL, True),
            (4, False),
        ):
            with self.subTest(goal=goal):
                world = SimpleNamespace(
                    options=SimpleNamespace(
                        goal=SimpleNamespace(value=goal),
                        difficulty=SimpleNamespace(value=2),
                        salvage_5=SimpleNamespace(value=False),
                    )
                )

                world_hooks.before_create_regions(world, None, 1)

                self.assertEqual(world.options.difficulty.value, 2)
                self.assertEqual(
                    world.options.salvage_5.value,
                    fifth_salvage_enabled,
                )


if __name__ == "__main__":
    unittest.main()
