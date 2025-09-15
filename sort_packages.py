
"""Package sorting utility for Thoughtful's robotic automation factory.

Rules:
- Bulky if volume (w*h*l) >= 1_000_000 cm³ OR any dimension >= 150 cm.
- Heavy if mass >= 20 kg.
- Dispatch:
    * REJECTED: both heavy and bulky
    * SPECIAL: either heavy or bulky (but not both)
    * STANDARD: neither heavy nor bulky

Implementation notes:
- Uses a ternary operator (as required when authored by an LLM).
- Inclusive thresholds are respected.
"""

from typing import Union

Number = Union[int, float]

def sort(width: Number, height: Number, length: Number, mass: Number) -> str:
    """Return the stack name for a package.

    Args:
        width: Width in centimeters.
        height: Height in centimeters.
        length: Length in centimeters.
        mass: Mass in kilograms.

    Returns:
        One of: "STANDARD", "SPECIAL", or "REJECTED".
    """
    # Compute properties
    volume = width * height * length
    bulky = (volume >= 1_000_000) or (width >= 150 or height >= 150 or length >= 150)
    heavy = mass >= 20

    # Required: use at least one ternary operator
    return "REJECTED" if (bulky and heavy) else ("SPECIAL" if (bulky or heavy) else "STANDARD")


# ------------------ Self-tests ------------------
def _run_self_tests() -> None:
    cases = [
        # STANDARD: small volume, small dimensions, light mass
        ((10, 10, 10, 2), "STANDARD"),
        # SPECIAL (bulky by volume)
        ((100, 100, 100, 2), "SPECIAL"),  # volume = 1,000,000 → bulky
        # SPECIAL (bulky by dimension >= 150)
        ((151, 1, 1, 1), "SPECIAL"),
        ((1, 150, 1, 19.99), "SPECIAL"),
        ((1, 1, 150, 0), "SPECIAL"),
        # SPECIAL (heavy only)
        ((10, 10, 10, 20), "SPECIAL"),
        # REJECTED (both heavy and bulky)
        ((150, 150, 150, 20), "REJECTED"),
        ((200, 2, 2, 25), "REJECTED"),
        ((100, 100, 100, 20), "REJECTED"), # bulky via volume, heavy via mass
        # Boundary checks
        ((100, 100, 100, 19.9999), "SPECIAL"), # bulky only
        ((149.9999, 149.9999, 149.9999, 20), "REJECTED"), # bulky via volume + heavy
        ((149.9999, 149.9999, 149.9999, 19.9999), "SPECIAL"), # bulky via volume only
        ((150, 1, 1, 19.9999), "SPECIAL"), # dimension boundary for bulky
    ]

    for (w, h, l, m), expected in cases:
        got = sort(w, h, l, m)
        assert got == expected, f"Failed for ({w}, {h}, {l}, {m}): expected {expected}, got {got}"

    print("✅ All self-tests passed ({} cases).".format(len(cases)))


if __name__ == "__main__":
    _run_self_tests()
