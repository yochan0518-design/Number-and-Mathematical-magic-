# Quiz Team 2-Digit Prime Code Generator using the Sieve of Eratosthenes (up to 99)

MAX_LIMIT = 99
TIME_LIMIT_MINUTES = 20


def sieve(n=MAX_LIMIT):
    """Return (list of all primes from 2 to n, number of crossings) for n of 2 or more."""
    if n < 2:
        return [], 0
    is_prime = [True] * (n + 1)
    is_prime[0] = False
    is_prime[1] = False
    crossings = 0
    prime = 2
    while prime * prime <= n:
        if is_prime[prime]:
            for multiple in range(prime * prime, n + 1, prime):
                is_prime[multiple] = False
                crossings = crossings + 1
        prime = prime + 1
    primes = []
    for k in range(2, n + 1):
        if is_prime[k]:
            primes.append(k)
    return primes, crossings


def two_digit_prime_codes(limit=MAX_LIMIT):
    """Return (two_digit_primes, steps) up to limit (capped at 99)."""
    capped = min(limit, MAX_LIMIT)
    primes, crossings = sieve(capped)
    codes = []
    steps = crossings
    for p in primes:
        steps = steps + 1
        if 10 <= p <= 99:
            codes.append(p)
    return codes, steps


def check_code(code, codes):
    """Return (is_valid_two_digit_prime, steps_checked)."""
    steps = 0
    for item in codes:
        steps = steps + 1
        if item == code:
            return True, steps
    return False, steps


def show(code, codes):
    valid, steps = check_code(code, codes)
    if valid:
        print(f"Code {code:>2} is a valid 2-digit prime team code (checked in {steps} step(s))")
    else:
        print(f"Code {code:>2} is NOT a valid 2-digit prime team code (checked {steps} step(s))")


def configure_within_window(minutes_used, window_minutes=TIME_LIMIT_MINUTES):
    """Check whether configuration finishes within the 20-minute window."""
    if minutes_used < 0:
        return None, 0
    remaining = window_minutes - minutes_used
    return remaining >= 0, remaining


valid_codes, total_steps = two_digit_prime_codes(MAX_LIMIT)
print("2-digit prime team codes (10..99):", valid_codes)
print("Total two-digit codes available:", len(valid_codes), "  Steps:", total_steps)
print()

for sample in [7, 11, 29, 49, 97]:
    show(sample, valid_codes)

print()
for minutes in [12, 20, 25]:
    on_time, remaining = configure_within_window(minutes)
    if on_time:
        print(f"Setup time {minutes} min -> Within {TIME_LIMIT_MINUTES}-min limit ({remaining} min left)")
    else:
        print(f"Setup time {minutes} min -> Over {TIME_LIMIT_MINUTES}-min limit by {abs(remaining)} min")

print()
try:
    raw = input("Type a 2-digit code to verify (or press Enter to finish): ").strip()
except EOFError:
    raw = ""
if raw == "":
    print("No code checked.")
elif raw.isdecimal():
    show(int(raw), valid_codes)
else:
    print("Please enter a whole number.")
