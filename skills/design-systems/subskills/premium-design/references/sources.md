# Sources and provenance

- `card-reference.svg`: original vector reference constructed to illustrate the
  default dark card material (`#101010` to `#000000` 135-degree linear fade,
  24-unit radius, `#FFFFFF12` 1-unit inset rim, `#FAFAFA` primary text,
  `#BDBDBD` secondary text). Its sample trend copy and blue link are illustrative
  only and not part of the design system; keep each product's own content and
  action styling.
- `seam-desktop.png`: layout-only screenshot captured from the Sliploom desktop
  application (`apps/desktop/src/{material,dashboard,send_ui,main,acrylic}.rs`;
  Android counterpart in
  `apps/android/app/src/main/java/org/projectseam/android/{SliploomMaterial,MainActivity}.kt`).
  Use for column alignment, spacing, and visual hierarchy calibration only —
  never ship it as product artwork or copy its brand assets into unrelated apps.
