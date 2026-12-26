"""The Achievement Zoo: every merged pull request adopts a new ASCII creature.

python zoo.py          -> a random creature wanders by
python zoo.py parade   -> every creature, in order of arrival
python zoo.py --check  -> make sure every enclosure is valid
"""
import random
import sys
from pathlib import Path

ZOO = Path(__file__).parent / "zoo"


def load():
    creatures = []
    for f in sorted(ZOO.glob("*.txt"), key=lambda f: int(f.name.split("-")[0])):
        name, _, art = f.read_text(encoding="utf-8").partition("\n")
        creatures.append((name.strip(), art.rstrip()))
    return creatures


def show(name, art):
    print(f"{art}\n  ~ {name} ~\n")


def main(args):
    creatures = load()
    if "--check" in args:
        assert creatures, "the zoo is empty"
        for name, art in creatures:
            assert name and art, f"broken enclosure: {name!r}"
        print(f"{len(creatures)} creatures, all enclosures secure.")
    elif not creatures:
        print("The zoo is empty. Merge a pull request to adopt a creature.")
    elif "parade" in args:
        for c in creatures:
            show(*c)
    else:
        show(*random.choice(creatures))


if __name__ == "__main__":
    main(sys.argv[1:])
