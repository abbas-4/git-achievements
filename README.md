# 🦒 The Achievement Zoo

A zoo where the only way to adopt a new animal is to merge a pull request.
Each enclosure lives in `zoo/` as a text file: first line is the creature's name, the rest is its portrait.

```
python zoo.py          # a random creature wanders by
python zoo.py parade   # every creature, in order of arrival
python zoo.py --check  # inspect the enclosures
```

## Rules of the zoo
1. One pull request, one creature.
2. No two creatures may share an enclosure.
3. Feeding the creatures is strictly a code-review matter (there are no code reviews).
