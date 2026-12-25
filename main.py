"""A dying phone keeps Maya's delivery secret."""

entry = "Maya, I'm at 1% and taking this to my grave: your delivery note said 'do not ring, husband thinks I'm dieting.' He just brought the bag in."
assert len(entry) <= 159
print(entry)

try:
    with open("/output/entry.txt", "w", encoding="utf-8") as output:
        output.write(entry)
except OSError:
    pass
