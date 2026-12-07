#!/usr/bin/env python3
"""Build scoped CSS tokens and check explicit solid-color contrast pairs.

No third-party packages are required. This is a token check, not an app audit.
"""

import argparse
import json
from pathlib import Path
import re
import sys

SKILL_ROOT = Path(__file__).resolve().parents[1]
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
KEY = re.compile(r"^[a-z][a-z0-9-]*$")


def load_tokens(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or data.get("default_theme") != "dark":
        raise ValueError("Expected version 1 tokens with the dark default theme.")
    if set(data["themes"]) != {"dark", "light"}:
        raise ValueError("Both dark and light themes are required.")
    if set(data["themes"]["dark"]) != set(data["themes"]["light"]):
        raise ValueError("Theme token names must match.")
    for group in [data["shared"], *data["themes"].values()]:
        for key, value in group.items():
            if not KEY.fullmatch(key) or not isinstance(value, str):
                raise ValueError(f"Invalid token: {key}")
            if any(char in value for char in "{};\n\r"):
                raise ValueError(f"Invalid CSS value for token: {key}")
    for theme in data["themes"].values():
        for item in data["contrast_checks"]:
            if item["minimum"] < 1:
                raise ValueError("A contrast threshold must be at least 1.")
            for key in [item["foreground"], *item["backgrounds"]]:
                if key not in theme or not HEX.fullmatch(theme[key]):
                    raise ValueError(f"Contrast token must be a six-digit hex color: {key}")
    return data


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
    return sum(v * w for v, w in zip(linear, (0.2126, 0.7152, 0.0722)))


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


def css_block(selector, tokens, scheme=None):
    lines = [f"{selector} {{"]
    if scheme:
        lines.append(f"  color-scheme: {scheme};")
    lines.extend(f"  --crf-{key}: {value};" for key, value in tokens.items())
    return "\n".join([*lines, "}"])


def build_css(data):
    return "\n\n".join([
        "/* Generated from tokens.json by scripts/theme.py. Import before cassette-ui.css. */",
        css_block("[data-crf]", {**data["shared"], **data["themes"]["dark"]}, "dark"),
        css_block('[data-crf="light"]', data["themes"]["light"], "light"),
        "@media print {\n" + css_block("[data-crf]", data["themes"]["light"], "light") + "\n}",
    ]) + "\n"


def audit(data):
    failures = []
    count = 0
    for name, theme in data["themes"].items():
        worst = (100, "")
        for item in data["contrast_checks"]:
            fg = item["foreground"]
            for bg in item["backgrounds"]:
                ratio = contrast(theme[fg], theme[bg])
                count += 1
                if ratio < worst[0]:
                    worst = (ratio, f"{fg} / {bg}")
                if ratio + 1e-9 < item["minimum"]:
                    failures.append(f"{name}: {fg} / {bg}: {ratio:.2f}:1 < {item['minimum']}:1")
        print(f"{name}: lowest checked ratio {worst[0]:.2f}:1 ({worst[1]})")
    for failure in failures:
        print(f"FAIL {failure}", file=sys.stderr)
    print(f"Checked {count} solid-color pairs. Failures: {len(failures)}.")
    print("Rendered type, overlays, focus, keyboard use, and chart series still need review.")
    return not failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tokens", type=Path, default=SKILL_ROOT / "assets/tokens.json")
    parser.add_argument("--css", type=Path, default=SKILL_ROOT / "assets/tokens.css")
    parser.add_argument("--write", action="store_true", help="Write CSS after contrast checks pass.")
    args = parser.parse_args()
    try:
        data = load_tokens(args.tokens)
        if not audit(data):
            return 1
        expected = build_css(data)
        if args.write:
            args.css.write_text(expected, encoding="utf-8")
            print(f"Wrote {args.css.name}.")
        elif not args.css.exists() or args.css.read_text(encoding="utf-8") != expected:
            print("FAIL CSS tokens are missing or stale. Run with --write.", file=sys.stderr)
            return 1
        else:
            print("CSS tokens match JSON.")
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
