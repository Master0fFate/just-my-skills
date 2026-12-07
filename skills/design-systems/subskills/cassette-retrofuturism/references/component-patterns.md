# Component patterns

## Contents

- [Apply the shared rules](#apply-the-shared-rules)
- [Build the application frame](#build-the-application-frame)
- [Build controls and forms](#build-controls-and-forms)
- [Present content and data](#present-content-and-data)
- [Show feedback and overlays](#show-feedback-and-overlays)
- [Adapt to the platform](#adapt-to-the-platform)

## Apply the shared rules

Use the color, spacing, type, and motion roles from `assets/tokens.json` at the skill root. Map these roles to the existing component system. Keep standard controls and their behavior.

- Carry the style through aligned instrument panels, illuminated frames, short angular headings, signal bands, and visible red display light. Keep reading surfaces sharp.
- Use display lettering for short titles. Use normal readable type for instructions, values, controls, and paragraphs. Use a mono face for codes and numeric readouts when useful.
- Use a visible horizontal stripe band in the masthead or main display. Carry its alignment through section dividers and active rails. Keep individual controls simple.
- Use strong phosphor bloom on the main display title, moderate glow on selected frame edges, and low light around reading surfaces. Keep body text, exact values, chart marks, and focus indicators sharp.
- Put static scan lines in display fields on a layer behind content. Keep texture and light sweeps out of reading text, form values, chart marks, source media, and working canvas content. Use solid content surfaces where needed.
- Use plain task labels such as “Save changes” and “Search files.” Use technical labels only when the product has that meaning.
- Show real data, real connection status, and real progress. Do not invent serial numbers, telemetry, controls, or a startup sequence to create the style.
- Give brand accent, selection, success, warning, and error separate semantic roles. Use an icon or explicit text with each state. Brand red alone must not signal danger.
- Keep the usable hit area rectangular. Apply notches or clipped corners to an inner decorative layer. Keep focus rings and touch targets outside that clipping.

## Build the application frame

### Application shell

Use a dark outer surface and one or two inset panel levels. Align the header, navigation, content, and optional detail rail to one spacing grid. Give the main display an illuminated frame or bright horizontal rail. Use static CRT texture in its dark field. Use fine dividers inside the frame. Avoid an equally bright border around every item.

Place the product name or page title in a short, condensed geometric display heading. Give the main heading a visible red halo with a sharp letter core. Add a clear stripe band and horizontal light trail in the display region. Let actual tools, context, and content determine the layout. Use stable content surfaces for long work sessions.

For dense tools, use a compact navigation rail and an optional detail panel. For reading or editing, give the document more width and space. A compact luminous masthead can carry the strongest treatment. For mobile, reduce regions but keep a luminous heading, a short signal band, and visible static texture in the main display.

### Navigation and toolbars

- Use real links for destinations and buttons for actions. Keep existing route, history, and keyboard behavior.
- Mark the current destination with a solid accent rule or inset marker, plus a clear text or shape change. Keep hover weaker than selection.
- Keep labels readable. Limit uppercase and wide letter spacing to short section labels.
- Group related tools with spacing or one divider. Avoid a separate glowing box for every action.
- Label icon-only controls with accessible names and tooltips where supported. Do not make a tooltip the only source of essential information.
- Keep frequent actions visible. Put secondary actions in a labeled menu when space is limited.

### Tabs and segmented choices

Use a compact row, thin baseline, and clear selected marker. Use tabs for switching panels within one view. Use links for separate routes and radio controls for mutually exclusive values. Preserve each control's keyboard model.

Keep the selected label crisp and stable. Avoid animated underlines that move continuously. Allow labels to wrap, scroll in a bounded strip, or change to a labeled menu on small screens.

## Build controls and forms

### Buttons

Use a strong primary action, quiet secondary actions, and a clearly labeled destructive action. Use small corner radii or square corners. Give surfaces a solid face, fine edge, and optional shallow inset line. The primary action can have an outer red halo; keep its label and focus ring sharp. Avoid large pill shapes unless the platform requires them.

Change border or surface on hover. Use a small surface change for pressed state. Keep geometry stable. Keep a strong outer focus ring. Set touch targets to at least 44 by 44 logical units where possible, even when the visible face is smaller.

Use a separate danger token, explicit action label, and supporting context for destructive actions. If brand red is also used, distinguish the action through text and icon meaning. Do not add a confirmation dialog unless the product requires one.

For pending actions, keep the button width stable, prevent duplicate submission, and show a useful label such as “Saving.” Show disabled controls with a readable disabled treatment and an explanation when needed.

### Fields, search, and selection

- Use inset dark surfaces, visible boundaries, and persistent labels. Keep field text free of glow and letter spacing effects.
- Keep placeholders supplementary. Preserve native autocomplete, password managers, input types, and validation behavior.
- Give focus a clear outer ring. Keep error text beside the field and associate it with the control.
- Preserve entered values after validation errors. State the problem and the required correction in plain text.
- Style checkboxes, radios, selects, and switches through the existing library or platform. Preserve names, roles, state, and keyboard control.
- Use a switch for an immediate on/off setting. Use a checkbox for a selection submitted with a form. Keep this distinction visible.
- Put search scope, filters, and clear controls near the query. Use actual result counts and a clear reset action.
- Keep sliders and other precise controls usable by keyboard. Provide a numeric entry option when the task needs exact values.

### Forms and settings

Group related fields into clear sections with short headings and thin rules. Use a small equipment-label treatment for section captions, not for all body text. Keep help text close to the field it explains.

Use one column on narrow screens. Use two columns only when labels and values remain easy to scan. Keep the primary action close to the task. Avoid fixed action bars that cover content or focused controls.

## Present content and data

### Cards and panels

Use cards for distinct objects or tasks. Use sections and dividers for related content. Give each panel a clear title, content area, and action location. Use a moderate illuminated outer edge or header rail for display panels, with a solid sharp interior for reading. Keep the highest intensity on the main display. Do not make a standard grid of equal feature cards the default layout for every product.

For selectable cards, show a check or explicit selected state. Use semantic links or buttons for interactive cards. Avoid nested click targets with conflicting behavior. Keep decorative corner marks outside the reading area.

### Tables and lists

Use thin row separators, quiet headers, and aligned values. Right-align quantities and use tabular numbers. Keep names and descriptions in normal text. Use compact metadata only where it helps the task.

Keep sort state, selection, pagination, and row actions visible. Preserve semantic headers and row associations. Add a mild row highlight for hover; use a stronger persistent marker for selection. Use sticky headers only when they help and do not hide focus.

On mobile, keep comparison data in a labeled horizontal scroll region or transform each row into labeled values. Preserve relationships and actions. Do not hide critical columns simply to fit the width.

### Charts and metrics

- Use a dark plotting surface, restrained grid lines, readable axes, and clear units. Reserve the brand accent for the main series or current value.
- Give additional series distinct colors and redundant encodings: direct labels, line styles, symbols, or patterns. Never encode a result with color alone.
- Keep chart marks sharp. Keep glow, texture, distortion, and perspective out of quantitative geometry.
- Use actual scales, data, time ranges, and status. Mark sample data explicitly. Use gauges or waveform shapes only when the data calls for them.
- Use mono or tabular digits for large readouts. Keep units adjacent and visually secondary. Do not animate numbers on every update.
- Provide accessible summaries and underlying values where practical. Make essential values available without hover.

### Reading, media, and canvas tools

For articles, documents, messages, and long forms, use normal sentence case, comfortable line height, and a limited reading width. Carry the style in a luminous masthead, signal bands, captions, and the illuminated frame. Keep the reading surface solid and calm. A reading product still needs a visible sample of the default display identity.

For media, use the retro frame around the image or video. Preserve the source content and its color. Do not tint photos, apply CRT distortion, or obscure playback controls by default.

For editors, maps, diagrams, and creative tools, keep the working canvas faithful to the content. Put the style in toolbars, inspectors, selection handles, and status areas. Use standard pan, zoom, selection, and shortcut behavior.

## Show feedback and overlays

### Loading, empty, error, and success states

Use a quiet progress bar, skeleton, or small indicator tied to actual work. Keep layout stable. Announce meaningful state changes without repeatedly interrupting assistive technology. Use a static pending label when motion is reduced.

For empty states, state what is missing and offer one useful next action. For errors, state the problem, preserve recoverable work, and offer a retry or correction. For success, confirm the completed action in place when possible.

Use icons and text with semantic state colors. Avoid flashing alarms, constant pulses, simulated diagnostics, or a full-screen “system boot” between normal tasks.

### Dialogs, menus, and notices

Use a solid raised panel, short geometric heading, moderate illuminated edge, and dark backdrop. Put any scan-line texture in the header field. Keep body text, form values, and focus rings sharp. Follow the platform's focus, dismissal, and keyboard rules. Return focus to the trigger after a modal closes.

Keep menus close to their trigger and inside the viewport. Make notices concise and actionable. Let critical messages remain until addressed. Do not make auto-dismiss notices the sole record of an important result.

## Adapt to the platform

### Mobile and touch

Keep touch targets large, text readable, and the task order clear. Reflow panels into a single main column. Use bottom navigation only when it fits the product's main destinations. Place secondary panels in drawers or separate views.

Support safe areas, orientation changes, text scaling, and the on-screen keyboard. Keep focused fields visible. Provide a tap path for every essential action. Keep hover effects optional.

### Native applications and other surfaces

Map surface, foreground, border, accent, state, spacing, type, and motion roles to the native theme system. Use standard platform controls for text input, menus, dialogs, navigation, and accessibility. Apply the visual treatment without replacing their behavior.

Use the platform's logical units and text scaling. Respect system contrast and reduced-motion settings. Stop decorative motion under reduced motion while retaining static glow and scan lines. In forced colors, remove effects that interfere with system colors. Use compatible local fonts when the display face lacks a script or character. Do not force wide tracking on scripts that do not support it.

For printable reports or exported charts, use the light surface tokens or a clean white background. Keep dark text, the geometric heading style, stripe motif, and restrained accent. Remove glow and motion. Verify the exported result separately.
