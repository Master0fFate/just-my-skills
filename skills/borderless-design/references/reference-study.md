# Reference study

## Evidence and limits

The visual reference is [fakecrime.bio/fate](https://fakecrime.bio/fate) and the supplied 692×789 screenshot. Live browser access encountered a human challenge; it was not bypassed. These are screenshot observations and design inferences, not extracted computed CSS or a claim to reproduce the live site's implementation.

Observed approximately in the screenshot:

- Three centered floating panels, about 500px wide starting at x=88. Hero y=34, height=428; account y=494, height=91; music y=617, height=110. The two gaps are about 32px. Hero rounding appears near 28px.
- A cool blue/violet starfield, a lighter smoky slate hero, darker lower panels, diffuse exterior shadows, and background features softened through the panels.
- A centered rounded avatar near 110px, “fate”, “wassup”, crisp white/gray icons with restrained light, and a small upper-right views pill.
- An account row with left avatar, name/metadata, and a quiet right-side Profile pill. A music row with left cover, center title/seek, and right playback/volume controls.

The retrieved text included “fate”, “wassup”, and “191 views”. That count is not live state and is deliberately not copied into the specimen. The supplied public destinations are [GitHub](https://github.com/Master0fFate) and [Spotify](https://open.spotify.com/user/therobergt); the specimen uses them only for intentional navigation.

## Material inference

A translucent slate tint plus moderate backdrop blur is a useful implementation hypothesis for the softened background, not a measured filter value. Separate tint, blur, diffuse elevation, and selective icon glow rather than replacing the effect with opaque matte cards. The canonical values and fallback roles live only in [borderless.css](../assets/borderless.css).

“Every element floats” means independently useful panels and controls feel suspended. It does not mean every text node gets a wrapper, every descendant gets blur, or every card gets a glossy gradient. Keep text crisp, let quiet microcontrols inherit the already softened backdrop, and reserve luminous effects for icons and selected controls. Do not add white beveled edges or rainbow refraction.

## Adapt beyond a profile

Keep the material relationships, not the profile's exact layout. For an app, start from the actual tasks and information hierarchy: one floating panel per independent group, spacious alignment within it, distinct primary/quiet actions, and solid functional fields where needed. A settings screen, compact player, or dashboard can use this system without copying an avatar, view counter, or social row. At higher information density, simplify the scene and use fewer blur layers rather than shrinking targets or nesting glass cards.

The preview uses original local SVG initials and abstract cover artwork as stand-ins, not the unavailable portrait or music artwork. It plays only user-selected local audio. Its Edit control replaces the screenshot's views pill with a real local operation; Appearance and Choose audio sit together in the footer outside the hero. The compact media row retains cover, wrapping title/seek/time, and horizontal playback/volume controls with 44px targets; narrow layouts can wrap actions to a second row. Routine audio status is visually hidden, while errors span the row with recovery text. Text edits last only until reload.

This labeled Glass preview explicitly starts with Dark and Glass selected to demonstrate the reference material. Consumer applications instead default Surface to System with no root `data-transparency`: System honors OS reduced transparency. Explicit Glass (`glass`) overrides only that OS preference; Solid (`reduce`) always uses the solid fallback without blur/glow. Increased contrast, forced colors, and unsupported filters always win over Glass. The Surface help explains the opt-in, and event-driven status near Appearance exposes when System reduces transparency or a stronger fallback applies; no OS setting is changed.

Re-evaluate contrast on the brightest and darkest composited scene regions in each theme and state. Blur/glow never guarantees legibility. Unsupported filters, System/Solid reduced-transparency fallbacks, increased contrast, and forced colors must retain structure and native behavior. See [MDN backdrop-filter](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter), [MDN reduced transparency](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency), and [foundations](foundations.md).
