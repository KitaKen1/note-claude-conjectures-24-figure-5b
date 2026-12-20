"""Audit reported aggregate counts. Optional input is the published Figure 5 SVG.
No reads, network calls, third-party packages, or fitted biological models.
"""
import argparse
import hashlib
import math
from pathlib import Path
from xml.etree import ElementTree as ET


# Genome Gazing #24, Figure 5b, caption and Method.
SISTER = (112, 164, 41, 55)   # matched junctions, all junctions, low and high expectation
POOLED = (13, 15, 5.6, 30)   # matched sites, all sites, expectation, preset minimum
PUBLISHED_SVG = "29f9a77297c2c66ec5b8810a36b4fa8687b6b8a5a183e006fc17ce559294f7a4"


def figure_check(file):
    """Read only the known, fixed SVG. Check bar heights to rounding precision."""
    data = file.read_bytes()
    if hashlib.sha256(data).hexdigest() != PUBLISHED_SVG:
        raise ValueError("The SVG differs from the Figure 5 file cited in the README.")
    drawing = ET.fromstring(data)
    ns = "{http://www.w3.org/2000/svg}"
    labels = {node.text for node in drawing.iter(ns + "text")}
    if not {"n = 164 junctions", "n = 15 junction sites"}.issubset(labels):
        raise ValueError("Unexpected units or denominators")
    # The 0 and 100 percent ticks are at y=370 and y=90.
    height = 370 - 90
    # The upper expectation is a white bar behind a darker (lower) bar.
    bars = {(int(el.get("x")), el.get("fill")): float(el.get("height"))
            for el in drawing.iter(ns + "rect") if el.get("width") == "64"}
    a, n, low, high = SISTER
    b, m, mean, _ = POOLED
    checks = [
        ("Sister observed", 420, "#E08057", n, a),
        ("Sister expected (low)", 500, "#DEDCD1", n, low),
        ("Sister expected (high)", 500, "#FFFFFF", n, high),
        ("10D observed", 628, "#E08057", m, b),
        ("10D expected", 708, "#DEDCD1", m, mean),
    ]
    for label, x, color, denominator, reported in checks:
        h = bars[x, color]
        if not math.isclose(h, height * reported / denominator, abs_tol=0.0051):
            raise ValueError(f"{label}: inconsistent height {h}")
        print(f"{label}: bar implies {h / height * denominator:.3f}, reported {reported}")
    print("Five bar heights agree to graphical rounding precision.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--svg", type=Path, help="Optional local copy of the cited SVG")
    args = parser.parse_args()
    a, n, lo, hi = SISTER
    b, m, e, minimum = POOLED
    print(f"Sister species: {a}/{n} junctions = {a/n:.1%}")
    print(f"Chance range: {lo/n:.1%} to {hi/n:.1%} of junctions")
    print(f"Observed minus expected: {a-hi} to {a-lo} junctions")
    print(f"Observed / expected: {a/hi:.2f} to {a/lo:.2f}")
    print(f"Pooled 10D: {b}/{m} sites = {b/m:.1%}, expected {e/m:.1%}")
    print(f"Site count relative to preset minimum: {m}/{minimum} = {m/minimum:.0%}")
    # This bound concerns sequencing runs, not sites. No random sampling is assumed.
    total, exploratory, contributing = 118, 89, 9
    earlier = total - exploratory
    lower = max(0, contributing - exploratory)
    upper = min(earlier, contributing)
    print(f"Contributing wild runs among the other {earlier}: {lower} to {upper} possible")
    if args.svg:
        figure_check(args.svg)


if __name__ == "__main__":
    main()
