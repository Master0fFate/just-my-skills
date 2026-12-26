#!/usr/bin/env python3
"""
palette.py — build a complete, role-assigned UI color palette from one primary color.

Method (hand-crafted, not generator-random):
  1. primary        -> tints (+lightness) and shades (-lightness)
  2. semantics      -> success / warning / danger / info, hue-shifted away from the primary if they collide
  3. gray ramp      -> primary hue at low saturation, 10 steps from near-black to white
  4. role tokens    -> bg, surface, border, text, primary-*, on-primary, semantic-* for LIGHT and DARK
  5. contrast audit -> WCAG ratios for every text/background pair that matters

Usage:
  python3 palette.py "#3E8EF4"                 # prints a report + CSS variables
  python3 palette.py "#3E8EF4" --json          # machine-readable
  python3 palette.py "#3E8EF4" --neutral       # fully neutral grays (saturation 0)
  python3 palette.py "#3E8EF4" --secondary "#FD9900"
  python3 palette.py "#3E8EF4" --css > tokens.css

No dependencies beyond the standard library.
"""
import argparse
import colorsys
import json
import sys


# ---------- color math ----------

def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        raise ValueError(f"bad hex: {h}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(c))) for c in rgb)


def hex_to_hsl(h):
    r, g, b = (c / 255 for c in hex_to_rgb(h))
    hh, l, s = colorsys.rgb_to_hls(r, g, b)
    return hh * 360, s * 100, l * 100


def hsl_to_hex(h, s, l):
    r, g, b = colorsys.hls_to_rgb((h % 360) / 360, max(0, min(100, l)) / 100, max(0, min(100, s)) / 100)
    return rgb_to_hex((r * 255, g * 255, b * 255))


def rel_luminance(h):
    def chan(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (chan(c) for c in hex_to_rgb(h))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = rel_luminance(a), rel_luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def grade(ratio, large=False):
    if ratio >= 7:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3 and large:
        return "AA-large"
    if ratio >= 3:
        return "AA-ui"
    return "FAIL"


def hue_distance(a, b):
    d = abs(a - b) % 360
    return min(d, 360 - d)


# ---------- palette construction ----------

RAMP_KEYS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
RAMP_LIGHTNESS = [97, 93, 86, 76, 64, 54, 44, 36, 28, 20, 12]


def ramp(hexcolor, name=None):
    """11-step ramp 50..950. The input color is placed at the slot whose lightness is
    nearest to it, so the ramp stays monotonic even if the seed is dark or light."""
    h, s, l = hex_to_hsl(hexcolor)
    nearest = min(range(len(RAMP_LIGHTNESS)), key=lambda i: abs(RAMP_LIGHTNESS[i] - l))
    out = {}
    for i, (k, t) in enumerate(zip(RAMP_KEYS, RAMP_LIGHTNESS)):
        if i == nearest:
            cr, cg, cb = hex_to_rgb(hexcolor)
            out[k] = f"#{cr:02x}{cg:02x}{cb:02x}"
            seed = k
        else:
            # soften saturation at the extremes so tints don't look neon and shades don't go muddy
            sat = s * (0.85 if t > 85 or t < 20 else 1.0)
            out[k] = hsl_to_hex(h, sat, t)
    out["seed"] = seed
    return out


def pick_on_color(bg):
    """White text if it passes AA (4.5:1); otherwise near-black."""
    return "#ffffff" if contrast(bg, "#ffffff") >= 4.5 else "#14191f"


def fill_step(r, start=500):
    """Pick the step used for a filled surface (button, badge) and the text color on it.
      1. seed with white text if AA (4.5:1)
      2. one step darker with white text if AA (barely visible brand drift)
      3. if the seed is genuinely bright (white < 3:1) keep the seed with dark text —
         the Spotify / Snapchat move for greens, ambers, cyans
      4. otherwise walk darker until white text passes."""
    order = [k for k in RAMP_KEYS if k >= start]
    for k in order[:2]:
        if contrast(r[k], "#ffffff") >= 4.5:
            return k, "#ffffff"
    if contrast(r[start], "#ffffff") < 3.0 and contrast(r[start], "#14191f") >= 4.5:
        return start, "#14191f"
    for k in order[2:]:
        if contrast(r[k], "#ffffff") >= 4.5:
            return k, "#ffffff"
    return start, "#14191f"


def ui_step(r, start=500, bgs=("#ffffff",)):
    for k in [k for k in RAMP_KEYS if k >= start]:
        if all(contrast(r[k], bg) >= 3.0 for bg in bgs):
            return k
    return RAMP_KEYS[-1]


def text_step(r, bg, start=800):
    for k in [k for k in RAMP_KEYS if k >= start]:
        if contrast(r[k], bg) >= 4.5:
            return k
    return RAMP_KEYS[-1]


def step_lightness_for_contrast(hexcolor, bg, min_ratio, delta):
    h, s, l = hex_to_hsl(hexcolor)
    cur = hexcolor
    for _ in range(100):
        if contrast(cur, bg) >= min_ratio:
            return cur
        l = max(0, min(100, l + delta))
        cur = hsl_to_hex(h, s, l)
        if l in (0, 100):
            break
    return cur


def light_hover_active(r, pk, pon):
    base = r[pk]
    h_cand = r[next_steps(pk, 1)]
    a_cand = r[next_steps(pk, 2)]
    if h_cand != a_cand and h_cand != base and contrast(h_cand, pon) >= 4.5 and contrast(a_cand, pon) >= 4.5:
        return h_cand, a_cand
    h, s, l = hex_to_hsl(base)
    hover = h_cand if (h_cand != base and contrast(h_cand, pon) >= 4.5) else hsl_to_hex(h, s, max(0, l - 5))
    if hover == base or contrast(hover, pon) < 4.5:
        hover = step_lightness_for_contrast(hsl_to_hex(h, s, min(100, l + 6)), pon, 4.5, 1)
    _, _, hl = hex_to_hsl(hover)
    active = a_cand if (a_cand != hover and a_cand != base and contrast(a_cand, pon) >= 4.5) else hsl_to_hex(h, s, max(4, hl - 5))
    if active == hover or contrast(active, pon) < 4.5:
        active = step_lightness_for_contrast(hsl_to_hex(h, s, min(100, hl + 6)), pon, 4.5, 1)
    return hover, active


def dark_fill_states(r, surface_bg):
    base = r[400]
    if contrast(base, surface_bg) < 4.5 or contrast(base, "#14191f") < 4.5:
        base = r[300]
    if contrast(base, surface_bg) < 4.5 or contrast(base, "#14191f") < 4.5:
        base = step_lightness_for_contrast(base, surface_bg, 4.5, 1)
    pon = pick_on_color(base)
    h, s, l = hex_to_hsl(base)
    hover = r[300] if base == r[400] else r[200]
    if contrast(hover, pon) < 4.5 or hover == base:
        hover = step_lightness_for_contrast(hsl_to_hex(h, s, min(95, l + 8)), pon, 4.5, 1)
    active = r[500] if base == r[400] else r[400]
    if contrast(active, pon) < 4.5:
        cand = hsl_to_hex(h, s, max(0, l - 6))
        if contrast(cand, pon) >= 4.5:
            active = cand
        else:
            active = step_lightness_for_contrast(cand, pon, 4.55, 1)
            if active == base:
                base = hsl_to_hex(h, s, min(92, l + 5))
                pon = pick_on_color(base)
                hover = step_lightness_for_contrast(hsl_to_hex(h, s, min(96, l + 11)), pon, 4.5, 1)
                active = step_lightness_for_contrast(hsl_to_hex(h, s, max(0, l - 1)), pon, 4.55, 1)
    return base, hover, active, pon


def next_steps(k, n=1):
    i = RAMP_KEYS.index(k)
    return RAMP_KEYS[min(i + n, len(RAMP_KEYS) - 1)]


def semantic(base_hue, primary_hue, sat, light, primary_sat=100, avoid_hues=()):
    hue = base_hue
    if primary_sat >= 10 and hue_distance(hue, primary_hue) < 18:
        direction = 1 if ((base_hue - primary_hue) % 360) < 180 else -1
        cand = (base_hue + direction * 25) % 360
        if all(hue_distance(cand, ah) >= 18 for ah in avoid_hues):
            hue = cand
        else:
            avoid = (primary_hue,) + tuple(avoid_hues)
            candidates = [(base_hue + d) % 360 for d in range(-25, 26)]
            safe = [c for c in candidates if min(hue_distance(c, a) for a in avoid) >= 20]
            if safe:
                hue = min(safe, key=lambda c: hue_distance(c, base_hue))
            else:
                hue = max(candidates, key=lambda c: (min(hue_distance(c, a) for a in avoid), -hue_distance(c, base_hue)))
    return hsl_to_hex(hue, sat, light)


def build(primary, secondary=None, neutral=False, include_gradient=False):
    primary = rgb_to_hex(hex_to_rgb(primary))
    if secondary:
        secondary = rgb_to_hex(hex_to_rgb(secondary))
    ph, ps, pl = hex_to_hsl(primary)

    gs = 0 if neutral else min(18, max(8, ps * 0.2))
    gray = {}
    gray_targets = {50: 98, 100: 96, 200: 91, 300: 84, 400: 68, 500: 52, 600: 40, 700: 30, 800: 20, 900: 13, 950: 8}
    for k, t in gray_targets.items():
        gray[k] = hsl_to_hex(ph, gs, t)
    if contrast(gray[600], gray[100]) < 4.5:
        gray[600] = step_lightness_for_contrast(gray[600], gray[100], 4.5, -1)

    danger_hex = semantic(2, ph, 72, 50, ps, avoid_hues=(38,))
    danger_hue = hex_to_hsl(danger_hex)[0]
    sem = {
        "success": semantic(142, ph, 62, 40, ps),
        "warning": semantic(38, ph, 92, 46, ps, avoid_hues=(danger_hue,)),
        "danger": danger_hex,
        "info": semantic(212, ph, 80, 48, ps),
    }

    ramps = {"primary": ramp(primary), "gray": gray}
    if secondary:
        ramps["secondary"] = ramp(secondary)
    for k, v in sem.items():
        ramps[k] = ramp(v)

    P, G = ramps["primary"], ramps["gray"]
    light_bgs = ("#ffffff", G[50], G[100])
    pk, pon = fill_step(P, P["seed"])
    phover, pactive = light_hover_active(P, pk, pon)
    pui = ui_step(P, P["seed"], light_bgs)
    light = {
        "bg": G[50], "bg-subtle": G[100], "surface": "#ffffff",
        "border": G[200], "border-strong": G[300],
        "text": G[900], "text-muted": G[600], "text-disabled": G[400],
        "primary": P[pk], "primary-hover": phover, "primary-active": pactive,
        "primary-ui": P[pui], "primary-subtle": P[50], "primary-subtle-text": P[text_step(P, P[50])], "on-primary": pon,
        "brand": P[P["seed"]],
    }
    dark_surface = hsl_to_hex(ph, gs, 16)
    dark_muted = G[400] if contrast(G[400], dark_surface) >= 4.5 else step_lightness_for_contrast(G[400], dark_surface, 4.5, 1)
    dp, dphover, dpactive, dpon = dark_fill_states(P, dark_surface)
    dpui = P[300] if contrast(P[300], dark_surface) >= 3.0 else step_lightness_for_contrast(P[300], dark_surface, 3.0, 1)
    dark = {
        "bg": G[950], "bg-subtle": G[900], "surface": dark_surface,
        "border": hsl_to_hex(ph, gs, 24), "border-strong": hsl_to_hex(ph, gs, 32),
        "text": G[100], "text-muted": dark_muted, "text-disabled": G[600],
        "primary": dp, "primary-hover": dphover, "primary-active": dpactive,
        "primary-ui": dpui, "primary-subtle": hsl_to_hex(ph, min(60, ps), 18), "primary-subtle-text": P[200],
        "on-primary": dpon,
    }
    for k in sem:
        R = ramps[k]
        if k == "warning" and contrast(R[R["seed"]], "#14191f") >= 4.5:
            sk, son = R["seed"], "#14191f"
        else:
            sk, son = fill_step(R, R["seed"])
        light[k] = R[sk]; light[f"{k}-ui"] = R[ui_step(R, R["seed"], light_bgs)]
        light[f"{k}-subtle"] = R[50]; light[f"{k}-text"] = R[text_step(R, R[50])]; light[f"on-{k}"] = son
        dk, _, _, dkon = dark_fill_states(R, dark_surface)
        dsub = hsl_to_hex(hex_to_hsl(R[500])[0], 50, 16)
        dtxt = R[300] if contrast(R[300], dsub) >= 4.5 else step_lightness_for_contrast(R[300], dsub, 4.5, 1)
        dark[k] = dk; dark[f"{k}-ui"] = R[300]; dark[f"{k}-subtle"] = dsub; dark[f"{k}-text"] = dtxt; dark[f"on-{k}"] = dkon
    if secondary:
        S = ramps["secondary"]
        sk2, son2 = fill_step(S, S["seed"])
        shover, _ = light_hover_active(S, sk2, son2)
        light.update({"secondary": S[sk2], "secondary-hover": shover, "secondary-subtle": S[50], "on-secondary": son2})
        ds, dshover, _, dson = dark_fill_states(S, dark_surface)
        dark.update({"secondary": ds, "secondary-hover": dshover, "secondary-subtle": hsl_to_hex(hex_to_hsl(secondary)[0], 50, 18), "on-secondary": dson})

    shadow_rgb = hex_to_rgb(G[900])
    dark_shadow_rgb = hex_to_rgb(G[950])
    prim_rgb = hex_to_rgb(P[500])
    shadows = {
        "shadow-1": f"0 1px 2px rgba({shadow_rgb[0]},{shadow_rgb[1]},{shadow_rgb[2]},.06)",
        "shadow-2": f"0 1px 2px rgba({shadow_rgb[0]},{shadow_rgb[1]},{shadow_rgb[2]},.05), 0 4px 12px rgba({shadow_rgb[0]},{shadow_rgb[1]},{shadow_rgb[2]},.08)",
        "shadow-3": f"0 2px 4px rgba({shadow_rgb[0]},{shadow_rgb[1]},{shadow_rgb[2]},.05), 0 12px 32px rgba({shadow_rgb[0]},{shadow_rgb[1]},{shadow_rgb[2]},.12)",
        "shadow-primary": f"0 8px 24px rgba({prim_rgb[0]},{prim_rgb[1]},{prim_rgb[2]},.30)",
    }
    dark_shadows = {
        "shadow-1": "none",
        "shadow-2": "0 0 0 1px rgba(255,255,255,.04)",
        "shadow-3": f"0 16px 48px rgba({dark_shadow_rgb[0]},{dark_shadow_rgb[1]},{dark_shadow_rgb[2]},.5)",
    }
    gradient = {}
    if include_gradient:
        gradient["primary-gradient"] = f"linear-gradient(135deg, {P[500]} 0%, {hsl_to_hex(ph + 24, ps, pl)} 100%)"
    return {"input": {"primary": primary, "secondary": secondary, "neutral_grays": neutral},
            "ramps": ramps, "light": light, "dark": dark, "shadows": shadows, "dark_shadows": dark_shadows, "gradient": gradient}


# ---------- audit ----------

def audit(theme):
    pairs = [
        ("text", "bg"), ("text", "surface"), ("text-muted", "bg"), ("text-muted", "bg-subtle"), ("text-muted", "surface"),
        ("text-disabled", "surface"), ("on-primary", "primary"), ("on-primary", "primary-hover"), ("on-primary", "primary-active"),
        ("primary-ui", "bg"), ("primary-ui", "bg-subtle"), ("primary-ui", "surface"),
        ("primary-subtle-text", "primary-subtle"), ("border", "surface"), ("border-strong", "surface"),
    ]
    if theme.get("on-primary") == "#ffffff" or rel_luminance(theme["bg"]) < 0.2:
        pairs += [("primary", "bg"), ("primary", "surface")]
    if "secondary" in theme:
        pairs += [("on-secondary", "secondary"), ("on-secondary", "secondary-hover")]
    for k in ("success", "warning", "danger", "info"):
        pairs += [(f"on-{k}", k), (f"{k}-text", f"{k}-subtle"), (f"{k}-ui", "surface")]
    rows = []
    for fg, bg in pairs:
        if fg in theme and bg in theme:
            r = contrast(theme[fg], theme[bg])
            is_ui = fg.startswith("border") or fg.endswith("-ui")
            info_only = fg == "text-disabled" or fg.startswith("border")
            g = grade(r, large=False)
            ok = True if info_only else (r >= 3 if is_ui else r >= 4.5)
            rows.append({"fg": fg, "bg": bg, "ratio": round(r, 2), "grade": g, "ok": ok,
                         "kind": "info" if info_only else ("ui" if is_ui else "text")})
    return rows


# ---------- output ----------

def to_css(p):
    lines = [":root {"]
    for name, r in p["ramps"].items():
        for k, v in r.items():
            if k == "seed":
                continue
            lines.append(f"  --{name}-{k}: {v};")
    lines.append("")
    for k, v in p["light"].items():
        lines.append(f"  --color-{k}: {v};")
    for k, v in p["shadows"].items():
        lines.append(f"  --{k}: {v};")
    for k, v in p["gradient"].items():
        lines.append(f"  --{k}: {v};")
    lines.append("}")
    lines.append('@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {')
    for k, v in p["dark"].items():
        lines.append(f"  --color-{k}: {v};")
    for k, v in p["dark_shadows"].items():
        lines.append(f"  --{k}: {v};")
    lines.append("}}")
    lines.append(':root[data-theme="dark"] {')
    for k, v in p["dark"].items():
        lines.append(f"  --color-{k}: {v};")
    for k, v in p["dark_shadows"].items():
        lines.append(f"  --{k}: {v};")
    lines.append("}")
    return "\n".join(lines)


def report(p):
    out = []
    out.append(f"PRIMARY {p['input']['primary']}  (grays {'neutral' if p['input']['neutral_grays'] else 'tinted toward primary hue'})")
    out.append("")
    for name, r in p["ramps"].items():
        out.append(f"{name:>10}: " + "  ".join(f"{k}:{v}" for k, v in r.items() if k != "seed"))
    for theme in ("light", "dark"):
        out.append("")
        out.append(f"--- {theme.upper()} ROLE TOKENS ---")
        for k, v in p[theme].items():
            out.append(f"  {k:<22} {v}")
        out.append(f"--- {theme.upper()} CONTRAST AUDIT ---")
        for row in audit(p[theme]):
            flag = "-- " if row["kind"] == "info" else ("ok " if row["ok"] else "!! ")
            out.append(f"  {flag}{row['fg']:<20} on {row['bg']:<16} {row['ratio']:>5}  {row['grade']}")
    out.append("")
    out.append("SHADOWS")
    for k, v in {**p["shadows"], **p["gradient"]}.items():
        out.append(f"  {k}: {v}")
    out.append("")
    out.append("!! = fails WCAG for its role (fix by nudging the fg/bg lightness and re-run).")
    out.append("-- = informational: disabled text and borders are exempt (aim >= 3:1 on input borders if you can).")
    out.append("Token roles: --color-primary = filled button and normal links (>=4.5:1; use --color-primary-subtle-text for links on light surfaces if primary is a bright fill); --color-primary-ui = non-text icons/rings/outlines (>=3:1); --color-brand = the seed swatch.")
    if p["light"]["primary"] != p["light"]["brand"]:
        out.append(f"NOTE: brand swatch {p['light']['brand']} is too light for white text, so filled buttons use {p['light']['primary']} (--color-primary). Keep --color-brand for logos/illustrative use.")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Build a role-assigned UI palette from a primary color.")
    ap.add_argument("primary", help="hex, e.g. #3E8EF4")
    ap.add_argument("--secondary", help="optional secondary hex")
    ap.add_argument("--neutral", action="store_true", help="fully neutral grays (no hue tint)")
    ap.add_argument("--gradient", action="store_true", help="opt in to emitting --primary-gradient")
    ap.add_argument("--json", action="store_true", help="emit JSON")
    ap.add_argument("--css", action="store_true", help="emit CSS custom properties only")
    a = ap.parse_args()
    try:
        p = build(a.primary, a.secondary, a.neutral, a.gradient)
    except ValueError as e:
        sys.exit(str(e))
    if a.json:
        p["audit"] = {"light": audit(p["light"]), "dark": audit(p["dark"])}
        print(json.dumps(p, indent=2))
    elif a.css:
        print(to_css(p))
    else:
        print(report(p))
        print()
        print(to_css(p))


if __name__ == "__main__":
    main()
