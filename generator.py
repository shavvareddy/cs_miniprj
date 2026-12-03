import math
import secrets
import string

MIN_LENGTH, MAX_LENGTH = 8, 64
CHARSETS = {
    "upper": string.ascii_uppercase,
    "lower": string.ascii_lowercase,
    "digits": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{};:,.?",
}


def generate_password(length, selected):
    """Return a random password with at least one character of each selected type."""
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        raise ValueError(f"Password length must be between {MIN_LENGTH} and {MAX_LENGTH}.")
    sets = [CHARSETS[name] for name in CHARSETS if name in selected]
    if not sets:
        raise ValueError("Select at least one character type.")
    pool = "".join(sets)
    chars = [secrets.choice(s) for s in sets]
    chars += [secrets.choice(pool) for _ in range(length - len(chars))]
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def check_strength(length, selected):
    """Estimate strength from entropy: length x log2(pool size)."""
    pool = sum(len(CHARSETS[name]) for name in CHARSETS if name in selected)
    bits = length * math.log2(pool)
    if bits < 50:
        label = "Weak"
    elif bits < 75:
        label = "Medium"
    else:
        label = "Strong"
    return label, round(bits)