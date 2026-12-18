import os

# Sayable to a manager, with the parrot doing the damage.
line = (
    "My neighbour's parrot learned my alarm, cancelled it in my voice, "
    "then wished me a lovely day off."
)

assert "\n" not in line
assert 1 <= len(line) <= 140, len(line)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
