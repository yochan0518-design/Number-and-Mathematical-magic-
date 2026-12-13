#This is A factor configurator.
def read_whole_number(prompt):
    """Return a whole number 0 or more, or None when nothing (or bad text) is typed."""
    try:
        text = input(prompt).strip()
    except EOFError:
        return None
    if text == "":
        return None
    if not text.isdecimal() or len(text) > 13 or int(text) > 10 ** 12:
        print("Please type a whole number from 0 to 1000000000000, for example 36.")
        return None
    return int(text)


def factors_brute(n):
    """Brute force: try every i from 1 to n. Makes n checks: O(n)."""
    found = []
    checks = 0
    for i in range(1, n + 1):
        checks = checks + 1
        if n % i == 0:
            found.append(i)
    return found, checks


def factors_pairs(n):
    """Try i only while i * i <= n; each factor i gives its partner n // i: O(sqrt n)."""
    small = []
    large = []
    checks = 0
    i = 1
    while i * i <= n:
        checks = checks + 1
        if n % i == 0:
            small.append(i)
            if i != n // i:
                large.append(n // i)
        i = i + 1
    large.reverse()
    return small + large, checks


for n in [36, 97, 100]:
    found, checks = factors_pairs(n)
    print(n, "has", len(found), "factors:", found)
    print("   checks: pairs", checks, "  brute force", factors_brute(n)[1])
print()
big = 1000000
print("n =", big, ": pairs", factors_pairs(big)[1], "checks, brute force", factors_brute(big)[1], "checks")

print()
n = read_whole_number("Type a whole number 1 or more (or press Enter to finish): ")
if n is None:
    print("No number checked.")
elif n == 0:
    print("0 has no list of factors: every number divides 0. Type 1 or more.")
else:
    found, checks = factors_pairs(n)
    print(n, "has", len(found), "factors:", found, "  checks:", checks)
