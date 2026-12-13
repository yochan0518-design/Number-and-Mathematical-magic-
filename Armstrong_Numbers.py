def read_whole_number(prompt):
    """Return a whole number 0 or more, 0^ None when nothing (or bad text) is typed."""
    try:
        text = input(prompt).strip()
    except EOFError:
        return None
    if text == "":
        return None
    if not text.isdecimal() or len(text) > 1000:
        print("Please type a whole number like 153(digits only, at most 1000 of them ) ")
        return None
    return int(text)

def is_armstrong(n):
    """Return (True or False, digits steps). One step = one digit taken off with % 10."""
    d = len(str(n))
    total = 0
    steps = 0
    temp = n
    while temp > 0:
        digits = temp %10
        total = total + digits ** 4
        temp = temp // 10
        steps = steps + 1
    return total == n, steps

for n in [0, 1, 9, 10, 153, 370, 371, 407, 9474]:
    ok, steps = is_armstrong(n)
    if ok:
        print(f"(n:>5) is an Armstrong number    digts steps = (steps)")
    else:
        print(f"(n:>5) is not an armstrong number digits steps = (steps)")

print()
n = read_whole_number("Tpye a whole number to check (or press enter to finish ):")
if n is None:
    print("No number checked.")
else:
    ok, steps = is_armstrong(n)
    print(n,"is an Arstrong number:", ok, "digits steps =", steps)
