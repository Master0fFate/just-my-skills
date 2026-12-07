# Workflows

## Select the mode

| Request | Action |
| --- | --- |
| Build an application in this style | Build the requested functions and apply the full design system. |
| Retrofit, restyle, or theme an existing application | Preserve the working product. Change its visual system and the layout needed to support it. |
| Create a mockup, specification, or concept | Produce the requested design output. Label any simulated data and inactive controls. |
| Apply this style to a named screen or component | Stay inside that scope. Update shared tokens only when their wider effect is intended. |
| Use a required light palette or other brand accent | Preserve the display type, signal bands, and hierarchy. Use the requested palette and verify its contrast. Keep visible light effects in dark display regions. |

Use the default dark red style when the user gives no further art direction. Do not ask the user to select among closely related style labels.

## New build

1. Identify the user's task and expected result. Build around that task.
2. Inspect the available framework, assets, tools, and deployment guidance. Use the established project stack when one exists.
3. Set the information structure before applying decoration. Define destinations, primary actions, data views, and secondary states.
4. Map the theme tokens to the stack. Choose a readable body font and a tall geometric display face. Read `crt-treatment.md`. Set strong, medium, and low effect regions before writing local styles.
5. Build one complete path, such as finding a record and opening its detail. Make controls work. Include the required static screen texture, phosphor bloom, light bleed, signal band, and illuminated frame.
6. Render the main view at normal size. Apply the visual pass/fail checks in `quality-checks.md` before expanding. Fix a generic dark-page result even when the code and controls work.
7. Apply the component rules to the rest of the requested scope. Include loading, empty, error, disabled, and success states where the flow needs them.
8. Adapt the layout for small screens and text growth. Reduce the area of decoration while keeping a visible sample of the display identity. Keep text readable.
9. Verify behavior, visual quality, and a useful secondary state. Use the appropriate application or file delivery workflow.

Do not add a backend, account system, payment flow, or data source solely to express the style. Build those features only when the task requires them. Use clearly marked sample data for a prototype when live data is unavailable.

## Retrofit an existing product

### Inspect before changing

Read repository instructions and inspect the current theme, reusable components, routes, and main user flows. Check which values are saved and where they are stored. Identify test commands and preview tools already in the project.

Capture a baseline view or note its structure. Record the important behavior: navigation, search, filters, editing, validation, sorting, persistence, keyboard controls, and responsive changes. Choose checks that cover the actual product.

### Change in a controlled order

1. Map existing surface, text, accent, state, border, spacing, and typography roles to the new tokens.
2. Update the shell and shared component layer. Prefer existing theme providers, CSS variables, or framework tokens. Add isolated display-effect layers at strong, medium, and low intensity.
3. Adapt page hierarchy and density only where needed. Keep all important content, controls, and routes reachable. Put the strongest CRT treatment in a masthead, main display, or useful product region.
4. Render one representative view. Check the visible style against the anchor and `quality-checks.md`. Confirm that texture does not cover data and glow does not blur control labels.
5. Apply the style to overlays, menus, forms, tables, errors, empty states, and responsive layouts.
6. Check every requested screen. Shared tokens can affect components outside the first screen.
7. Re-run the meaningful baseline flows and existing relevant tests. Resolve regressions caused by the change.

Preserve API contracts, identifiers, event handlers, data models, storage keys, permissions, and meaningful semantics unless the user also requests a behavior change. Keep existing validation and accessible control behavior.

Do not replace a working product with a static demonstration. Do not rebuild its component system solely to obtain a different border or font. Avoid indiscriminate text replacement and broad global CSS rules that can affect embedded content.

When a required structural change could affect behavior, explain the concrete reason in the work update. Use the smallest change that achieves the requested result.

## Adapt to the product type

| Product | Primary design decision |
| --- | --- |
| Dashboard or operations tool | Use a luminous display header and moderate frame light. Keep comparisons, units, status, and actions clear. Use sharp, accurate data. |
| Planner or task tool | Make task order and completion state clear. Keep editing fast and labels plain. |
| Reading or writing application | Keep long text on quiet surfaces with normal type. Use a strong CRT masthead and moderate frame treatment. |
| Store or catalogue | Preserve natural product images, prices, filters, and purchase flow. |
| Audio, video, or creative application | Keep content faithful. Apply the style to tools and panels around the canvas. |
| Mobile or native application | Keep platform navigation, safe areas, input behavior, and scalable text. |
| Game interface | Match gameplay needs. Keep HUD data readable under motion and varied scene brightness. |
| Presentation, report, or chart export | Use the relevant artifact workflow. Adapt the same type and geometry for a stable, readable output. |

Do not add a sidebar or a set of metric cards when the product has no use for them. Do not use a standard startup-card page or stock 3D chip as the starting composition. Build the visual structure from horizontal display regions and the product's actual work.

## Work with other skills and tools

Use this skill for style and product-level design decisions. Use the relevant implementation skill for building, editing, previewing, exporting, and publishing the deliverable. Follow repository and platform instructions for code changes.

Use native layout, CSS, SVG, or the chart system for exact geometry and interactive controls. Use image generation only for an actual image asset the product needs. Do not render live interface text or controls as an image.

Keep unavailable tools separate from design decisions. If a browser or native preview is unavailable, inspect the code and available outputs. Report the missing visual verification. Code inspection, token contrast checks, asset generation, and logic tests cannot establish the visual match. Do not claim to have seen a rendered screen.

## Deliver

Explain the completed result first. Give the preview or artifact through its normal route. Briefly state the applied design choices, checks performed, and any material limits.

For a retrofit, state that the requested behavior was preserved only after checking it. Identify any intentional behavior change separately. Do not describe a style token check as a complete accessibility audit.
