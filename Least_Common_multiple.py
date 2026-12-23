#Least common multiple configurator:
def gcd_brute(first, second):
    """Brute force: try min(first, second), then 1 less, ... down to 1. Returns (gcd, steps)."""
    steps = 0
    for candidate in range(min(first, second), 0, -1):
        steps = steps + 1
        if first % candidate == 0 and second % candidate == 0:
            return candidate, steps
    return max(first, second), steps


def gcd_euclid(first, second):
    """Euclid's algorithm. Returns (gcd, steps). The order of first and second does not matter."""
    steps = 0
    while second != 0:
        first, second = second, first % second
        steps = steps + 1
    return first, steps


def lcm(first, second):
    """Returns the least common multiple of two non-negative whole numbers."""
    if first == 0 or second == 0:
        return 0
    g, _ = gcd_euclid(first, second)
    return (first * second) // g


def show_lcm(first, second):
    print(f"lcm({first}, {second}) = {lcm(first, second)}")


for first, second in [(16, 24), (24, 16), (12, 8), (1071, 462), (0, 5), (832040, 514229)]:
    show_lcm(first, second)

print()
try:
    text = input("Type two whole numbers with a space between (or just press Enter to finish): ")
except EOFError:
    text = ""
parts = text.split()
if not parts:
    print("No numbers typed: demo only.")
else:
    try:
        first, second = int(parts[0]), int(parts[1])
        if len(parts) != 2 or first < 0 or second < 0 or first == second == 0:
            print("Please type exactly two whole numbers, 0 or more, not both 0.")
        else:
            show_lcm(first, second)
    except (ValueError, IndexError):
        print("Please type exactly two whole numbers, 0 or more, not both 0.")
