BIT_VALUES = {"0": 0, "1": 1}


def binary_to_int(text):
    """Return (value, steps), or (None, 0) for empty text or a character that is not 0 or 1."""
    text = text.strip()
    if text == "":
        return None, 0
    for bit in text:
        if bit not in BIT_VALUES:
            return None, 0
    total = 0
    steps = 0
    for bit in text:
        total = total * 2 + BIT_VALUES[bit]
        steps = steps + 1
    return total, steps


def show(text):
    cleaned = text.strip()
    value, steps = binary_to_int(cleaned)
    if value is None:
        print(f"  '{text}' is not a binary number (use only 0 and 1)")
    else:
        print(f"{cleaned:>10} = {value:<5} steps = {steps}")


for sample in ["0", "1", "101", "1101", "101010", "102"]:
    show(sample)

print()
try:
    typed = input("Type a binary number (or press Enter to finish): ").strip()
except EOFError:
    typed = ""
if typed == "":
    print("No binary number checked.")
else:
    show(typed)
